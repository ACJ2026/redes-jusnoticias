"""Muestra de control: casos reales ya resueltos que el tablero tiene que seguir encontrando.

Esquema de trabajo del 01/12/2026 (AGENTS.md, definición de «Listo»). La muestra está
congelada en tests/muestra_control.json: no lee data/*.json ni depende de la red. Prueba el
mecanismo de coincidencia por título (match de scripts/actualizar.py) con casos reales:
- cada publicación de la muestra se asigna a su nota, aunque compitan otras 19 notas;
- si se saca su nota, la publicación no se asigna a ninguna otra (no inventa repercusión).
Si un cambio de detección rompe esta prueba, se consulta con Ignacio antes de tocar la muestra.
"""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FUENTE = (ROOT / "scripts/actualizar.py").read_text(encoding="utf-8")
MUESTRA = json.loads((ROOT / "tests/muestra_control.json").read_text(encoding="utf-8"))


def mecanismo():
    """Toma de actualizar.py solo las funciones de comparación, sin ejecutar la descarga."""
    trozos = [
        FUENTE[FUENTE.index("def strip(h)"):FUENTE.index("def shing(")],
        FUENTE[FUENTE.index("def addd("):FUENTE.index("\n", FUENTE.index("def addd("))],
        FUENTE[FUENTE.index("def match("):FUENTE.index("MED = [")],
    ]
    ns = {}
    exec("import re, html, unicodedata, datetime as dt\n" + "\n".join(trozos), ns)
    return ns


def notas(ns, sin=None):
    return [dict(n, tk=ns["toks"](n["titulo"] + " " + n["cuerpo"]))
            for n in MUESTRA["notas"] if n["id"] != sin]


def item(p):
    return {"t": p["titulo"], "d": p["fecha"], "medio": p["medio"], "url": p["url"]}


class MuestraControlTest(unittest.TestCase):
    def test_la_muestra_esta_completa(self):
        ids = {n["id"] for n in MUESTRA["notas"]}
        self.assertEqual(len(MUESTRA["muestra"]), 10)
        self.assertTrue(set(MUESTRA["muestra"]) <= ids)
        for nid in MUESTRA["muestra"]:
            medios = {p["medio"] for p in MUESTRA["publicaciones"] if p["nota_id"] == nid}
            self.assertGreaterEqual(len(medios), 2, nid)

    def test_cada_publicacion_va_a_su_nota(self):
        ns = mecanismo()
        ns["JN"] = notas(ns)
        for p in MUESTRA["publicaciones"]:
            with self.subTest(nota=p["nota_id"], medio=p["medio"]):
                res = ns["match"]([item(p)])
                self.assertEqual([r["nid"] for r in res], [p["nota_id"]])

    def test_sin_su_nota_no_se_asigna_a_otra(self):
        ns = mecanismo()
        for p in MUESTRA["publicaciones"]:
            with self.subTest(nota=p["nota_id"], medio=p["medio"]):
                ns["JN"] = notas(ns, sin=p["nota_id"])
                self.assertEqual(ns["match"]([item(p)]), [])


if __name__ == "__main__":
    unittest.main()
