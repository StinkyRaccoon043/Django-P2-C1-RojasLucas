from django.shortcuts import render
from django.http import HttpResponse

from .services import cargar_categorias, cargar_dispositivos, cargar_zonas


def _estado_zona(consumo_total, limite_kwh):
    if not limite_kwh:
        return "Sin límite"

    porcentaje = (consumo_total / limite_kwh) * 100
    if porcentaje >= 100:
        return "Crítico"
    if porcentaje >= 70:
        return "Advertencia"
    return "Normal"


def _build_zona_data(zona, categorias):
    dispositivos = [
        item for item in cargar_dispositivos() if item.get("zona_id") == zona.get("id")
    ]

    total_consumo = sum(float(item.get("consumo_kwh", 0) or 0) for item in dispositivos)
    consumo_promedio = total_consumo / len(dispositivos) if dispositivos else 0
    limite = float(zona.get("limite_kwh", 0) or 0)
    porcentaje_limite = (total_consumo / limite * 100) if limite else 0

    dispositivos_detallados = []
    for item in dispositivos:
        categoria_id = item.get("categoria_id")
        categoria = next(
            (
                categoria_item.get("nombre")
                for categoria_item in categorias
                if categoria_item.get("id") == categoria_id
            ),
            "Sin categoría",
        )
        dispositivos_detallados.append(
            {
                **item,
                "categoria": categoria,
                "estado": item.get("estado", "Sin estado"),
                "consumo_kwh": float(item.get("consumo_kwh", 0) or 0),
            }
        )

    return {
        **zona,
        "cantidad_dispositivos": len(dispositivos),
        "consumo_total": round(total_consumo, 2),
        "consumo_promedio": round(consumo_promedio, 2),
        "porcentaje_limite": round(porcentaje_limite, 1),
        "estado": _estado_zona(total_consumo, limite),
        "dispositivos": dispositivos_detallados,
    }


def inicio(request):
    contexto = {
        "sistema": "EcoEnergy",
        "mensaje": "Monitoreo energético responsable",
        "asignatura": "Programación Back End",
    }

    return render(
        request,
        "dispositivos/inicio.html",
        contexto,
    )


def catalogo(request):
    dispositivos = cargar_dispositivos()

    dispositivos_normalizados = []
    for item in dispositivos:
        item_normalizado = dict(item)
        item_normalizado["estado"] = item_normalizado.get("estado", "no confirmado")
        dispositivos_normalizados.append(item_normalizado)

    activos = sum(
        1 for item in dispositivos_normalizados
        if item.get("estado") == "Activo"
    )

    contexto = {
        "dispositivos": dispositivos_normalizados,
        "total": len(dispositivos_normalizados),
        "total_activos": activos,
    }
    return render(request, "dispositivos/catalogo.html", contexto)


def zonas(request):
    zonas = cargar_zonas()
    categorias = cargar_categorias()
    zonas_con_metricas = [_build_zona_data(zona, categorias) for zona in zonas]
    return render(request, "dispositivos/zonas.html", {"zonas": zonas_con_metricas})


def zona_detalle(request, zona_id):
    zonas = cargar_zonas()
    categoria_por_id = {item.get("id"): item for item in cargar_categorias()}
    zona = next((item for item in zonas if item.get("id") == zona_id), None)

    if zona is None:
        return HttpResponse("Zona no encontrada", status=404)

    zona_datos = _build_zona_data(zona, list(categoria_por_id.values()))

    return render(
        request,
        "dispositivos/zonas.html",
        {
            "zona": zona_datos,
            "dispositivos": zona_datos["dispositivos"],
            "total_dispositivos": zona_datos["cantidad_dispositivos"],
            "consumo_total": zona_datos["consumo_total"],
            "consumo_promedio": zona_datos["consumo_promedio"],
            "porcentaje_limite": zona_datos["porcentaje_limite"],
            "estado_zona": zona_datos["estado"],
            "categoria_zona": categoria_por_id.get(zona_id, {}).get("nombre", "Sin categoría"),
        },
    )


def dispositivos_zona(request, zona_id):
    zonas = cargar_zonas()
    categorias = cargar_categorias()
    zona = next((item for item in zonas if item.get("id") == zona_id), None)

    if zona is None:
        return HttpResponse("Zona no encontrada", status=404)

    zona_datos = _build_zona_data(zona, categorias)

    return render(
        request,
        "dispositivos/zonas.html",
        {
            "zona": zona_datos,
            "dispositivos": zona_datos["dispositivos"],
            "total_dispositivos": zona_datos["cantidad_dispositivos"],
            "consumo_total": zona_datos["consumo_total"],
            "consumo_promedio": zona_datos["consumo_promedio"],
            "porcentaje_limite": zona_datos["porcentaje_limite"],
            "estado_zona": zona_datos["estado"],
        },
    )