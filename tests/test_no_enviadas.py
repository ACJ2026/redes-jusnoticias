"""Notas que no se mandaron a medios: quedan fuera del porcentaje (pedido de Ignacio, 01/12/2026).

Prueban el mecanismo con datos inventados, no cantidades de los datos reales:
- una nota marcada y sin medios queda afuera; con al menos un medio, nunca;
- el botón (lo guardado en Cloudflare) manda sobre la lista de entrada, en los dos sentidos;
- guardar pide la clave y el mismo origen.
"""
import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FUNCION = ROOT / "functions/api/envios.js"
PLANTILLA = (ROOT / "templates/tablero.html").read_text(encoding="utf-8")
RESUMEN = (ROOT / "publico/tablero-plausible.js").read_text(encoding="utf-8")
REPORTE = (ROOT / "publico/reporte.js").read_text(encoding="utf-8")


def api(expr):
    codigo = "const m = await import(process.argv[1]); try { console.log(JSON.stringify(" + expr + ")); } catch (e) { console.log(JSON.stringify({error: e.message})); }"
    salida = subprocess.run(["node", "--input-type=module", "-e", codigo, FUNCION.as_uri()], capture_output=True, text=True, check=True)
    return json.loads(salida.stdout)


def fuera(no_enviadas, repercusion, manual, ids, notas=()):
    """Ejecuta la regla del tablero (fueraDeMedios) con datos inventados."""
    inicio = PLANTILLA.index("  const NO_ENVIADAS = ")
    fin = PLANTILLA.index("  async function cargarEnvios()")
    regla = PLANTILLA[inicio:fin]
    codigo = (
        "const D = " + json.dumps({"no_enviadas": no_enviadas, "repercusion": repercusion, "notas": list(notas)}) + ";\n"
        + regla
        + "for (const [id, enviada] of " + json.dumps(manual) + ") envioManual.set(id, enviada);\n"
        + "console.log(JSON.stringify(" + json.dumps(ids) + ".map(fueraDeMedios)));"
    )
    salida = subprocess.run(["node", "-e", codigo], capture_output=True, text=True, check=True)
    return json.loads(salida.stdout)


CON_MEDIO = [{"nota_id": 2, "confianza": "Alta", "url": "https://medio.example/nota"}]
DESCARTADA = [{"nota_id": 3, "confianza": "Baja", "url": "https://medio.example/otra"}]


class NoEnviadasTest(unittest.TestCase):
    def test_marcada_y_sin_medios_queda_afuera(self):
        self.assertEqual(fuera([{"nota_id": 1}], [], [], [1, 9]), [True, False])

    def test_con_un_medio_nunca_queda_afuera(self):
        self.assertEqual(fuera([{"nota_id": 2}], CON_MEDIO, [], [2]), [False])
        # Una coincidencia descartada no es un medio: la nota sigue afuera.
        self.assertEqual(fuera([{"nota_id": 3}], DESCARTADA, [], [3]), [True])

    def test_el_boton_manda_sobre_la_lista(self):
        # Destildada: se mandó, cuenta. Marcada a mano una que no estaba en la lista: queda afuera.
        self.assertEqual(fuera([{"nota_id": 1}], [], [[1, True], [5, False]], [1, 5]), [False, True])

    def test_documentos_queda_afuera_salvo_que_haya_salido_en_un_medio(self):
        # Categoría «Documentos» de WordPress (dato de Ignacio, 01/12/2026).
        notas = [{"id": 7, "documentos": True}, {"id": 2, "documentos": True}, {"id": 8}]
        self.assertEqual(fuera([], CON_MEDIO, [], [7, 2, 8], notas), [True, False, False])
        # El botón también manda sobre «Documentos».
        self.assertEqual(fuera([], [], [[7, True]], [7], notas), [False])

    def test_actualizar_marca_las_notas_de_documentos(self):
        fuente = (ROOT / "scripts/actualizar.py").read_text(encoding="utf-8")
        self.assertIn("&_fields=id,date,title,content,categories'", fuente)
        ns = {}
        exec(fuente[fuente.index("CATEGORIA_DOCUMENTOS = "):fuente.index("JN, notas = [], []")], ns)
        self.assertTrue(ns["es_documento"]([2, 417]))
        self.assertFalse(ns["es_documento"]([2, 69]))
        self.assertFalse(ns["es_documento"](None))
        self.assertIn("if es_documento(x.get('categories')): nota['documentos'] = True", fuente)

    def test_cambio_valido(self):
        self.assertEqual(api("m.leerCambio({nota_id: '15002', enviada: true})"), {"nota_id": 15002, "enviada": True})
        self.assertIn("error", api("m.leerCambio({nota_id: 0, enviada: true})"))
        self.assertIn("error", api("m.leerCambio({nota_id: 15002, enviada: 'no'})"))
        self.assertIn("error", api("m.leerCambio(null)"))

    def test_guardar_pide_clave_y_mismo_origen(self):
        fuente = FUNCION.read_text(encoding="utf-8")
        self.assertIn('claveCorrecta(auth.startsWith("Bearer ")', fuente)
        self.assertIn("if (!sameOrigin(request))", fuente)

    def test_el_porcentaje_usa_solo_las_mandadas(self):
        self.assertIn("ns = nsTodas.filter(n => !fueraDeMedios(n.id))", PLANTILLA)
        self.assertIn("notasPublicadas: nsTodas.length", PLANTILLA)
        self.assertIn("cargarEnvios()]).then(", PLANTILLA)
        self.assertIn("T.fueraDeMedios(n.id)", RESUMEN)
        # El resumen nombra la serie como lo que cuenta: las mandadas, no todas las publicadas (Codex, PR #180).
        self.assertIn("nombre: 'Notas mandadas a medios'", RESUMEN)
        self.assertNotIn("nombre: 'Notas publicadas'", RESUMEN)
        self.assertIn("'Notas mandadas a medios'", REPORTE)

    def test_se_mando_se_ve_en_azul_y_no_en_rojo(self):
        # Pedido de Ignacio (01/12/2026): «se mandó» destacado en azul, «no se mandó» en rojo.
        self.assertIn(".envio-btn{", PLANTILLA)
        self.assertIn("background:var(--accent)", PLANTILLA[PLANTILLA.index(".envio-btn{"):PLANTILLA.index(".envio-btn.no-enviada")])
        self.assertIn(".envio-btn.no-enviada{background:transparent;color:var(--bad)", PLANTILLA)
        self.assertIn("'✗ No se mandó' : '✓ Se mandó'", PLANTILLA)

    def test_la_clave_se_recuerda_y_se_borra_si_es_incorrecta(self):
        # Pedido de Ignacio (01/12/2026): la clave se pone una sola vez por dispositivo.
        self.assertIn("claveRevision = localStorage.getItem('jusnoticias_revision_key')", PLANTILLA)
        self.assertNotIn("sessionStorage.getItem('jusnoticias_revision_key')", PLANTILLA)
        self.assertIn("if (response.status === 401) { claveRevision = ''; try { localStorage.removeItem('jusnoticias_revision_key'); } catch {} }", PLANTILLA)

    def test_lista_de_entrada_bien_formada(self):
        lista = json.loads((ROOT / "data/no_enviadas.json").read_text(encoding="utf-8"))["notas"]
        ids = [f["nota_id"] for f in lista]
        self.assertEqual(len(ids), len(set(ids)))
        for f in lista:
            self.assertIsInstance(f["nota_id"], int)
            self.assertTrue(f["motivo"].strip())


if __name__ == "__main__":
    unittest.main()
