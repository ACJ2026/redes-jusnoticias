"""Lo que el verificador excluyó no vuelve a contar al fusionar filas (falla del 01/12/2026).

Mecanismo con filas inventadas, sin datos reales: una coincidencia más débil del mismo enlace
no revive una exclusión; una confirmación real (texto o revisión manual) sí manda.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from historial import deduplicar_publicaciones, respetar_exclusion, respetar_exclusiones

URL = "https://medio.example/nota-1"
EXCLUIDA = "Excluida del conteo: no hay evidencia suficiente de que sea la misma nota"


def fila(metodo, confianza, **extra):
    return {"nota_id": 1, "medio": "Medio", "url": URL, "metodo": metodo, "confianza": confianza, **extra}


class RespetarExclusionesTest(unittest.TestCase):
    def test_coincidencia_tematica_no_revive_una_exclusion(self):
        actual = fila("Revisión completa · coincidencia temática (a verificar)", "Media")
        historica = fila(EXCLUIDA, "Baja")
        salida = deduplicar_publicaciones([actual, historica], actuales={id(actual)})
        self.assertEqual(len(salida), 1)
        self.assertEqual(salida[0]["confianza"], "Baja")
        self.assertIn(EXCLUIDA, salida[0]["metodo"])

    def test_filas_ya_guardadas_se_corrigen_sin_borrarse(self):
        filas = [fila("Revisión completa (solo títulos) + " + EXCLUIDA, "Media"),
                 fila("Revisión completa", "Alta")]
        self.assertEqual(respetar_exclusiones(filas), 1)
        self.assertEqual([f["confianza"] for f in filas], ["Baja", "Alta"])
        self.assertEqual(len(filas), 2)

    def test_una_confirmacion_real_manda(self):
        for metodo in ("Verificada automáticamente: título y contenido comparados con la nota oficial + " + EXCLUIDA,
                       "Revisión completa (confirmado por texto) + " + EXCLUIDA,
                       "Revisión completa (mismo caso con redacción propia) + " + EXCLUIDA,
                       "Revisión completa (mismo caso con redacción propia, hallado por buscador) + " + EXCLUIDA,
                       EXCLUIDA + " + confirmado en revisión manual"):
            with self.subTest(metodo=metodo):
                f = fila(metodo, "Alta")
                self.assertFalse(respetar_exclusion(f))
                self.assertEqual(f["confianza"], "Alta")
        manual = fila(EXCLUIDA, "Alta", revision_manual={"decision": "confirmar"})
        self.assertFalse(respetar_exclusion(manual))

    def test_solo_titulo_no_alcanza_contra_el_verificador(self):
        # Una coincidencia por título no confirma: lo que el verificador leyó y excluyó sigue afuera.
        for metodo in ("Revisión completa (solo títulos) + " + EXCLUIDA, "Revisión completa + " + EXCLUIDA):
            with self.subTest(metodo=metodo):
                f = fila(metodo, "Media")
                self.assertTrue(respetar_exclusion(f))
                self.assertEqual(f["confianza"], "Baja")

    def test_actualizar_aplica_la_regla_antes_de_la_revision_manual(self):
        fuente = (ROOT / "scripts/actualizar.py").read_text(encoding="utf-8")
        self.assertLess(fuente.index("respetar_exclusiones(rep)"), fuente.index("rep = aplicar_revision_manual("))


if __name__ == "__main__":
    unittest.main()
