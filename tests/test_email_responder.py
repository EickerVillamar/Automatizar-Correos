import unittest
from src.email_responder import clasificar_correo, responder_correo, RESPUESTAS


class TestEmailResponder(unittest.TestCase):

    def test_clasificar_soporte(self):
        self.assertEqual(
            clasificar_correo("Error en el sistema", "La aplicacion no funciona desde ayer"),
            "soporte",
        )

    def test_clasificar_facturacion(self):
        self.assertEqual(
            clasificar_correo("Consulta", "No me llego la factura del mes pasado"),
            "facturacion",
        )

    def test_clasificar_reclamo(self):
        self.assertEqual(
            clasificar_correo("Reclamo", "Estoy muy insatisfecho con el servicio"),
            "reclamo",
        )

    def test_clasificar_general(self):
        self.assertEqual(
            clasificar_correo("Saludos", "Queria saber los horarios de atencion"),
            "general",
        )

    def test_responder_soporte(self):
        self.assertEqual(
            responder_correo("Bug", "Encontre un bug al iniciar sesion"),
            RESPUESTAS["soporte"],
        )

    def test_responder_facturacion(self):
        self.assertEqual(
            responder_correo("Pago", "Quisiera confirmar si mi pago fue procesado"),
            RESPUESTAS["facturacion"],
        )

    def test_responder_general(self):
        self.assertEqual(
            responder_correo("Hola", "Buenas tardes"),
            RESPUESTAS["general"],
        )


if __name__ == '__main__':
    unittest.main()
