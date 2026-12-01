// Notas que no se mandaron a medios (pedido de Ignacio, 01/12/2026).
// La lista de entrada está en data/no_enviadas.json; desde la tabla de Notas se destilda (se mandó)
// o se marca (no se mandó). Ese cambio se guarda acá y manda sobre la lista de entrada.
// Usa la misma base (REVISIONES_DB) y la misma clave (REVISIONES_CLAVE) que la revisión manual.
// Lectura libre (el tablero la necesita para calcular el porcentaje); guardar pide clave.
const MAX_BODY = 2048;
const CREAR = `CREATE TABLE IF NOT EXISTS envios_medios (
  nota_id INTEGER PRIMARY KEY, enviada INTEGER NOT NULL, marcado_por TEXT, actualizado TEXT NOT NULL
)`;

const respuesta = (data, status = 200) => new Response(JSON.stringify(data), {
  status,
  headers: {
    "Content-Type": "application/json; charset=utf-8",
    "Cache-Control": "no-store",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "same-origin"
  }
});

function claveCorrecta(value, expected) {
  if (!value || !expected) return false;
  const a = new TextEncoder().encode(value);
  const b = new TextEncoder().encode(expected);
  let diff = a.length ^ b.length;
  for (let i = 0; i < Math.max(a.length, b.length); i++) diff |= (a[i] || 0) ^ (b[i] || 0);
  return diff === 0;
}

function sameOrigin(request) {
  const origin = request.headers.get("Origin");
  if (!origin) return false;
  try { return new URL(origin).origin === new URL(request.url).origin; } catch { return false; }
}

// Un cambio válido: una nota y si se mandó (true) o no (false) a medios.
export function leerCambio(body) {
  const b = body && typeof body === "object" ? body : {};
  const notaId = Number(b.nota_id);
  if (!Number.isSafeInteger(notaId) || notaId <= 0) throw new Error("La nota no es válida.");
  if (typeof b.enviada !== "boolean") throw new Error("Falta indicar si la nota se mandó a medios.");
  return { nota_id: notaId, enviada: b.enviada };
}

export async function onRequestGet({ env }) {
  if (!env.REVISIONES_DB) return respuesta({ error: "El registro de envíos a medios no está configurado todavía." }, 503);
  try {
    await env.REVISIONES_DB.prepare(CREAR).run();
    const { results = [] } = await env.REVISIONES_DB.prepare("SELECT nota_id, enviada FROM envios_medios").all();
    return respuesta({ envios: results.map(r => ({ nota_id: Number(r.nota_id), enviada: Boolean(r.enviada) })) });
  } catch {
    return respuesta({ error: "No se pudo leer el registro de envíos a medios." }, 503);
  }
}

export async function onRequestPost({ request, env }) {
  if (!env.REVISIONES_DB || !env.REVISIONES_CLAVE) return respuesta({ error: "El registro de envíos a medios no está configurado en el servidor." }, 503);
  if (!sameOrigin(request)) return respuesta({ error: "Solicitud de otro origen rechazada." }, 403);
  const auth = request.headers.get("Authorization") || "";
  if (!claveCorrecta(auth.startsWith("Bearer ") ? auth.slice(7) : "", env.REVISIONES_CLAVE)) return respuesta({ error: "Clave incorrecta." }, 401);
  if (Number(request.headers.get("Content-Length") || 0) > MAX_BODY) return respuesta({ error: "La solicitud es demasiado grande." }, 413);
  let cambio;
  try { cambio = leerCambio(await request.json()); } catch (error) { return respuesta({ error: error.message || "La solicitud no contiene datos válidos." }, 400); }
  try {
    await env.REVISIONES_DB.prepare(CREAR).run();
    await env.REVISIONES_DB.prepare(`
      INSERT INTO envios_medios (nota_id, enviada, marcado_por, actualizado) VALUES (?, ?, ?, ?)
      ON CONFLICT(nota_id) DO UPDATE SET enviada = excluded.enviada, marcado_por = excluded.marcado_por, actualizado = excluded.actualizado
    `).bind(cambio.nota_id, cambio.enviada ? 1 : 0, "Usuario del tablero", new Date().toISOString()).run();
    return respuesta({ ok: true, ...cambio });
  } catch {
    return respuesta({ error: "No se pudo guardar el cambio. No se modificó el tablero." }, 503);
  }
}
