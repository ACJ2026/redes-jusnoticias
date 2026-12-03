# Instrucciones para Claude (mismo contenido que AGENTS.md)

Este repositorio es el tablero de repercusión de Juschubut Noticias (https://jusnoticias.pages.dev). Antes de cualquier cambio, leé este archivo, `docs/REGLAS_IA.md` y la sección «Trabajo en curso» al principio de `BITACORA.md`.

`REGLAS.md` y `CONTINUIDAD_IA.md` son históricos: no se usan para trabajar (ver el aviso al principio de cada uno).

Reglas obligatorias (detalle y errores ya cometidos en `docs/REGLAS_IA.md`):

1. Nada directo en `main`: siempre rama + PR; fusionar solo con `validar`, `pruebas-historial` y Cloudflare Pages en verde.
2. Confirmar o descartar publicaciones de una nota puntual se hace en `data/revision_manual.json` o con los botones del tablero, nunca con listas por nota en el código.
3. Las pruebas verifican mecanismos, no cantidades de los datos reales (`data/*.json`).
4. No cambiar la concurrencia de `.github/workflows/actualizar.yml` (`cancel-in-progress: false`) ni lanzar corridas en cadena.
5. Consultar con Ignacio antes de cambiar qué se cuenta o cómo se detecta una publicación.
6. Leer el motivo real de un error antes de corregir; no declarar nada resuelto sin una corrida exitosa y la fecha nueva en `data/actualizado.txt`.
7. Revisar PR abiertos y últimos cambios de `main` antes de empezar; anotar todo en `BITACORA.md`.
8. No borrar filas históricas ni inventar resultados. Escribir en español, en lenguaje simple.
9. Toda difusión de una nota de JusNoticias cuenta (copia, versión propia o copia de otro medio).
10. Las mejoras de detección son hacia adelante: no completar notas anteriores salvo pedido de Ignacio.

Comprobaciones antes de abrir un PR:
- `python3 -m unittest discover -s tests -v`
- Si cambia `templates/tablero.html`: `python3 scripts/armar_publico.py data/notas2.json data/rep2.json data/redes2.json data/canales.json data/medios.json publico/tablero_publico.html && cp publico/tablero_publico.html publico/index.html`

## Esquema de trabajo (desde el 01/12/2026, pedido de Ignacio)

En una frase: Claude escribe cada cambio con su prueba, Codex lo revisa por escrito en el PR si tiene cupo, nada se une sin pruebas en verde, y todo queda anotado en `BITACORA.md` para que cualquiera pueda retomarlo.

### Etapa actual: congelado

Mientras el tablero se estabiliza no se agregan funciones nuevas. Solo se corrigen fallas comprobadas, cada una con una prueba que la reproduce. Algo nuevo entra solo si Ignacio lo pide; se anota abajo, en «Excepciones autorizadas», con fecha.

### Quién hace qué

| Quién | Dónde | Qué hace | Qué no hace nunca |
|---|---|---|---|
| Ignacio | Chat «Tablero ·» con Claude; GitHub si quiere mirar | Pide, autoriza excepciones, decide los desacuerdos, da el «sí» | No tiene que escribir código ni comandos |
| Claude | Sesión de Claude Code conectada a este repositorio | Escribe los cambios con sus pruebas, abre el PR, contesta a Codex, une el PR cuando todo pasa, actualiza la bitácora | No une sin pruebas en verde; no hace sin el «sí» lo que lo necesita |
| Codex | Revisor automático de OpenAI en los PR de GitHub | Deja observaciones por escrito; vuelve a revisar con `@codex review` | No escribe en `main`; no aprueba solo |
| GPT (relevo) | Chat de ChatGPT de Ignacio | Si Claude no tiene crédito, retoma desde «Trabajo en curso» con estas mismas reglas | No sabe nada que no esté escrito en el repositorio |

### Circuito de cada cambio

1. Rama + PR, con la prueba de la falla o del cambio.
2. Comprobaciones en verde: `validar`, `pruebas-historial` (incluyen la muestra de control) y Cloudflare Pages.
3. **Revisión de Codex, si tiene cupo.** Si Codex contesta que se quedó sin cupo («usage limits») o la revisión falla, alcanza con las comprobaciones en verde: se deja escrito en el PR y en la bitácora que se unió sin revisión de Codex. Si Codex revisa, sus observaciones se atienden antes de unir.

### Cupo de Codex (decisión de Ignacio, 03/12/2026)

- **Situación:** Codex usa el plan gratis de ChatGPT, con un límite **mensual**. Se agotó a fines de noviembre y se renueva alrededor del **25/12/2026**: hasta entonces no revisa, ni solo ni con `@codex review`. Se eligió esperar, sin plan pago ni revisor propio con la API.
- **Mientras no haya cupo:**
  - Los cambios se unen con las comprobaciones en verde. Se anota en el PR y en la bitácora que no hubo revisión de Codex.
  - Si el cambio toca qué se cuenta o cómo se detecta una publicación, Claude le pide a Ignacio una **revisión de respaldo de GPT** en el PR y la espera antes de unir. GPT lee el repositorio y comenta en el PR; las conversaciones del chat no gastan el cupo de Codex. Sus observaciones se tratan igual que las de Codex.
- **Cuando vuelva el cupo:**
  - Codex queda en **«solo cuando se pide»**: Ignacio apaga la revisión automática en la configuración de Codex.
  - Claude escribe `@codex review` solo en los PR que cambian código (`scripts/`, `functions/`, `templates/`, `publico/*.js`, `tests/` o `.github/workflows/`). En los PR que solo cambian `BITACORA.md` o documentos no se pide.
4. Unir y anotar en `BITACORA.md` (qué, por qué, PR, resultado) y actualizar «Trabajo en curso».

### Desacuerdos con Codex

Claude verifica cada observación. Si es correcta, la corrige con una prueba y pide `@codex review`. Si no lo es, contesta en el PR con la evidencia, y esa parte no se une hasta que decida Ignacio. Ante la duda, gana la opción más segura.

### Qué necesita el «sí» de Ignacio

- Cambiar qué se cuenta, cómo se detecta una publicación o lo que muestra el tablero (incluye la regla 5).
- Mandar algo afuera o publicarlo en otro lugar que no sea el tablero.
- Tocar secretos o permisos (Cloudflare, Google, Meta).

Los arreglos de fallas que no cambian lo que se ve ni lo que se cuenta los une Claude, con las comprobaciones en verde.

### Excepciones autorizadas

- **Siempre:** la actualización automática (`actualizar.yml`) y la reconstrucción del HTML público (`reconstruir-publico.yml`) escriben directo en `main`. Es lo único que entra a `main` sin PR.
- **Siempre:** las confirmaciones y descartes que hace Ignacio con los botones del tablero.
- **01/12/2026 — Notas no enviadas a medios fuera del porcentaje** (pedido y «sí» de Ignacio). Lista de entrada en `data/no_enviadas.json`; botón «¿Se mandó a medios?» en la tabla de Notas (`functions/api/envios.js`). Una nota con al menos un medio nunca queda afuera. Botón en azul (se mandó) y rojo (no se mandó), PR #181.
- **01/12/2026 — Notas de la categoría «Documentos» de WordPress fuera del porcentaje** (dato de Ignacio: no se mandan ni se van a mandar a medios). `scripts/actualizar.py` guarda `documentos: true` en cada nota de esa categoría (id 417) y el tablero la deja afuera sola; el botón puede cambiarla. Una nota con al menos un medio sigue contando.
- **01/12/2026 — La clave de los botones se recuerda en cada dispositivo** (pedido de Ignacio, PR #182). Va en `localStorage`; si da «clave incorrecta» se borra y se vuelve a pedir. Cómo borrarla en una compu compartida: `docs/CLOUDFLARE_PAGES.md`, paso 6.

### Definición de «Listo»

El tablero está listo cuando se cumplen las tres cosas:

1. La **muestra de control** (`tests/muestra_control.json`, prueba `tests/test_muestra_control.py`) está en verde en cada PR: 10 notas reales con 2 publicaciones confirmadas cada una, que el tablero tiene que seguir encontrando sin asignarlas a otra nota.
2. **30 días seguidos** de actualizaciones automáticas sin fallas, con la fecha al día en `data/actualizado.txt`. Se cuentan desde el 01/12/2026, en la pestaña Actions.
3. **Visitas** responde con datos de Google durante ese período.

Si una falla corta la racha, se anota en la bitácora y los 30 días vuelven a empezar.

### Memoria compartida

Ningún asistente recuerda conversaciones anteriores. La memoria está en el repositorio:

| Archivo | Qué guarda | Quién lo actualiza |
|---|---|---|
| `CLAUDE.md` / `AGENTS.md` | Qué es el proyecto, reglas, etapa, roles, excepciones, «Listo» (mismo texto en los dos) | Claude, con autorización de Ignacio |
| `BITACORA.md` | Arriba, «Trabajo en curso»; abajo, cada cambio con fecha y evidencia | Claude (o GPT de relevo), al terminar cada tarea |
| `docs/REGLAS_IA.md` | Reglas con detalle y errores ya cometidos | Claude, cuando se agrega una regla |
| `docs/MANUAL_TABLERO.md` | Cómo se lee el tablero y qué mide cada fuente | Claude, cuando se comprueba algo |

**Relevo:** si Claude se queda sin crédito, GPT lee «Trabajo en curso» y sigue desde ahí. Al volver, Claude lee lo que hizo GPT antes de seguir. Por eso la bitácora se actualiza siempre, aunque la tarea sea chica.

## Orden de chats (regla de Ignacio, 04/11/2026)

Cada chat es de un solo proyecto, y su nombre empieza con el proyecto:

| Prefijo del chat | Proyecto | Repositorio |
|---|---|---|
| «Jurisprudencia ·» | Búsqueda de fallos, fichas y notas para JusNoticias | `ignacervo-cell/panel-agentes` |
| «AME ·» | AME, incluidos el Financiero, la cartera, Bitso y BTC | `ignacervo-cell/panel2` |
| «Tablero ·» | Tablero de repercusión de JusNoticias | `ACJ2026/redes-jusnoticias` |
| «Trading ·» | Copy trading en BingX y otros brokers para lo mismo, separado de AME | `ignacervo-cell/mi-trading` |
| «Personal ·» | Temas personales | — |

Si Ignacio pide algo de **otro** proyecto, no se hace en este chat:
1. se le manda al chat de ese proyecto con `send_message`, con el contexto necesario (los chats se buscan con `list_sessions` por el prefijo del título);
2. si no existe, se crea uno con `create_session`, con su repositorio y un título con el prefijo;
3. se le avisa a Ignacio a qué chat se pasó;
4. si no está claro de qué proyecto es, se le pregunta antes.

El chat que recibe el pedido no publica, no sube cambios y no borra nada sin la confirmación de Ignacio en ese chat.
