# Django-P2-C1-RojasLucas
Aquí tienes un **README.md inicial** para tu proyecto *Proyecto Integrado / EcoEnergy* en Django. Está redactado en español, con secciones claras y listas para que lo uses como base:

```markdown
# Proyecto Integrado / EcoEnergy

## Descripción y objetivo
EcoEnergy es un proyecto Back End desarrollado con **Python y Django**.  
Su propósito es servir como base para la gestión de procesos y datos relacionados con eficiencia energética, ofreciendo una arquitectura escalable y modular para futuras integraciones.

---

## Requisitos previos
Antes de comenzar, asegúrate de contar con:
- **Python** instalado en tu sistema.
- **Git** para la clonación del repositorio.
- **pip** para la instalación de dependencias.
- Un sistema operativo con soporte para entornos virtuales (Windows, macOS o Linux).

---

## Clonación del repositorio
```bash
git clone <URL-del-repositorio>
cd EcoEnergy
```
*(Reemplaza `<URL-del-repositorio>` con la dirección real de tu repositorio.)*

---

## Creación y activación de entorno virtual (.venv)
```bash
python -m venv .venv
```

Activación:
- **Windows (PowerShell):**
  ```bash
  .venv\Scripts\Activate
  ```
- **macOS/Linux (bash/zsh):**
  ```bash
  source .venv/bin/activate
  ```

---

## Comandos de verificación
Verifica que el entorno está activo y que Python/pip funcionan correctamente:
```bash
python --version
pip --version
```

---

## Instalación de dependencias
Instala los paquetes necesarios desde `requirements.txt`:
```bash
pip install -r requirements.txt
```

## Ejecución y verificación
```bash

python manage.py check
python manage.py test
python manage.py runserver

```

---
## Rutas funcionales

Inicio (/): Muestra la página principal de EcoEnergy. 
Zonas (/zonas/): Lista todas las zonas con límite, dispositivos, consumo y estado.
Detalle de zona (/zonas/<id>/): Muestra la información y dispositivos de una zona específica.
Dispositivos por zona (/zonas/<id>/dispositivos/): Muestra los dispositivos asociados a una zona.
Catálogo (/dispositivos/): Muestra todos los dispositivos, sus estados y consumo.
Resumen por zona (/resumen-zonas/): Compara el consumo, límite y estado de todas las zonas.

---

## pruebas realizadas

se realizaron una variedad de pruebas para identificar la funcionalidad de la pagina ante distintas situaciones.

## estado de ALERTA o normal

se probo creando zonas con limite de consumo menor al que los dispositivos utilizaban, lanzando una advertencia de color rojo con el mensaje de alerta cuando se superaba.

Viendose en el detalle un mensaje que dice NORMAL cuando el consumo total de los dispositivos era menor.

## zona sin dispositivos

se creo una cuarta zona de manera temporal con un limite de 250 kwh sin dispositivos, que mostraba el mensaje de normal, ademas de mostrar 0 consumo de kwh y un mensaje que notifica que la zona no cuenta con registros.

##  prueba de control de errores

se probo con la ruta: http://127.0.0.1:8000/admin/zonas/401 

lo cual enviaba un mensaje de error que indica en el que no se encontro la zona solicitada, ademas de esto se ofrece una opcion para volver a la interfaz de vuelta.
---

## Uso de IA

Se utilizó Copilot como herramienta de apoyo durante el desarrollo del proyecto. La IA se uso en la organización y mejora de las plantillas HTML, la revisión de la lógica implementada, la definición de estados visuales para los dispositivos y la propuesta de casos de prueba.

La IA se utilizó como apoyo para analizar alternativas y detectar posibles mejoras, pero las decisiones finales y la integración del código fueron realizadas en el proyecto.

Entre las solicitudes realizadas a Copilot se encuentran:

"puedes hacer que en la seccion de zonas se presente con el detalle, kwh, cantidad de dispositivos, consumo total y su estado"
"quiero que en mantenimiento se indique con color azul, en revision con amarillo y los inactivo en gris"
"que pruebas se pueden hacer para verificar el funcionamiento de calculo de dispositivos y error 404?"
