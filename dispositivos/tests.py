from django.test import TestCase
from django.urls import reverse


class CatalogoTests(TestCase):
    def test_catalogo_con_dispositivos_sin_estado(self):
        response = self.client.get(reverse("dispositivos:catalogo"))

        self.assertEqual(response.status_code, 200)
        self.assertIn("dispositivos", response.context)
        self.assertEqual(len(response.context["dispositivos"]), 8)
        self.assertEqual(response.context["total_activos"], 0)


class ZonasTests(TestCase):
    def test_lista_de_zonas(self):
        response = self.client.get(reverse("dispositivos:zonas"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["zonas"]), 3)
        self.assertContains(response, "zona 1")
        self.assertContains(response, "Cantidad de dispositivos")
        self.assertContains(response, "Límite")

    def test_detalle_de_zona_individual(self):
        response = self.client.get(reverse("dispositivos:zona_detalle", args=[2]))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["zona"]["id"], 2)
        self.assertContains(response, "zona 2")
        self.assertContains(response, "Dispositivos")
        self.assertContains(response, "Consumo total")
        self.assertContains(response, "Categoría")
        self.assertContains(response, "Estado de la zona")
