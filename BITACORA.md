# Bitácora técnica — Tablero de repercusión JusNoticias

> Documento de continuidad para personas y asistentes de IA. Leer antes de cambiar código o datos. Registrar aquí cada intervención relevante y actualizar el estado al terminar.

## Trabajo en curso

> Se actualiza al terminar cada tarea. Es lo primero que lee quien retome el trabajo (Claude o GPT de relevo). Reglas y esquema: `AGENTS.md`.

**Última actualización:** 01/12/2026 (Claude).

- **Etapa:** congelado desde el 01/12/2026. Solo arreglos de fallas comprobadas, cada uno con su prueba. Algo nuevo solo si lo pide Ignacio.
- **En curso:** PR «Lo que excluyó el verificador no vuelve a contar» (rama `claude/respetar-exclusiones`), con el «sí» de Ignacio del 02/12. Antes, el 01/12, se unieron el esquema de trabajo (PR #179), las notas no enviadas a medios (PR #180) y las de «Documentos» (PR #185).
- **Racha para «Listo»:** se cuenta desde el 01/12/2026. Necesita 30 días seguidos de actualizaciones sin fallas y Visitas con datos.
- **Codex:** sin cupo hasta alrededor del 25/12/2026 (plan gratis, límite mensual agotado). Mientras tanto se une con las pruebas en verde. En los cambios que tocan qué se cuenta, se pide revisión de respaldo de GPT antes de unir. Cuando vuelva, pasa a «solo cuando se pide» (ver `AGENTS.md`, «Cupo de Codex»).
- **Pendiente de Ignacio:**
  - Revisar en Notas → «Solo sin repercusión» las 63 notas marcadas como no enviadas y destildar las que sí se mandaron. También marcar las convocatorias de adopción que no se mandaron: quedaron adentro por duda.
  - Activar Cloudflare Web Analytics (proyecto jusnoticias → Metrics → Web Analytics → Enable).
  - Borrar el secreto `GEMINI_API_KEY` de Cloudflare: ya no se usa.
  - Decidir si se pide el permiso de alcance de Facebook o de comentarios de Instagram. Como el tablero está congelado, entrarían como excepción.
  - Avisar cuando esté todo ok para el informe final para Planificación y Gestión. Incluye el comparativo de los poderes judiciales de la Patagonia y la auditoría de redes.
- **Siguiente paso:** revisar cada pocos días que las actualizaciones sigan sin fallas (racha para «Listo»).

## Objetivo y reglas de trabajo

- Mantener el tablero existente de repercusión de JusNoticias y ampliarlo sin perder el historial de notas, medios y redes.
- Registrar los cambios en esta bitácora y en commits descriptivos.
- No sobrescribir ni reconstruir los archivos históricos de datos para añadir nuevas fuentes.
- No declarar una integración operativa hasta verificarla en producción con credenciales válidas.
- No guardar secretos, tokens ni claves privadas en el repositorio.
- Trabajar en ramas de cambios; no editar `main` directamente.
- Distinguir entre código implementado, pruebas locales, ejecución de GitHub Actions y despliegue de Vercel. Una etapa no prueba automáticamente las otras.

## Arquitectura observada al iniciar esta intervención (histórico, octubre de 2026: hoy el tablero está en Cloudflare Pages, no en Vercel)

- Tablero público estático: `publico/tablero_publico.html`; Vercel publica la carpeta `publico/` y usa `publico/index.html`.
- La plantilla HTML vive en `templates/tablero.html` como texto plano versionado; `scripts/armar_publico.py` la lee con `pathlib` y los datos se insertan en el marcador `/*DATOS*/`.
- Recolección histórica de noticias y repercusión: `scripts/actualizar.py`, con datos en `data/notas2.json`, `data/rep2.json`, `data/medios.json`, `data/redes2.json` y `data/canales.json`.
- API existente de redes sociales: `api/redes.js`; usa variables de entorno de Vercel para credenciales de Meta y, opcionalmente, YouTube.
- Automatización de actualización: `.github/workflows/actualizar.yml`.
- No se encontró al inicio una API de Google Analytics 4 ni de Search Console conectada al tablero.

## Datos de Site Kit proporcionados por el usuario

Período del informe: 22/09/2026–19/10/2026.

- Usuarios/tráfico general informado por Site Kit: aproximadamente 6,5 mil; variación -11,7 % contra los 28 días anteriores.
- Canales: búsqueda orgánica 45,2 %, directo 41,6 %, social orgánico 10,2 %, referencia 1,5 %, otros 1,5 %.
- Search Console: 114 mil impresiones (-12,7 %), 2,7 mil clics (-16 %) y 3 mil visitantes únicos desde búsquedas (-9,4 %).
- Móvil representa 59,7 % de los dispositivos.
- Página principal: 962 páginas vistas; noticia sobre indemnización a una pasajera en Comodoro Rivadavia: 1.351 páginas vistas.
- LCP de laboratorio en móvil: 12,0 s (deficiente); datos de usuarios reales muestran LCP 2,2 s (bueno).
- Estas cifras son una captura aportada por el usuario, no una conexión automática ni una validación independiente de las APIs.

## Incidencias previas conocidas

- En la ejecución de GitHub Actions identificada como run `39428259025`, el paso de generación pública falló por doble llamada a `.decode("utf-8")` en la línea de plantilla de `scripts/armar_publico.py`. El error fue `AttributeError: 'str' object has no attribute 'decode'`. La corrección prevista es dejar un solo `.decode("utf-8")`.
- En ese run, la comprobación de conservación de historial informó OK antes de fallar la generación pública. También se registró un error aislado de JSON en la fuente Atento Chubut; el log indicó que el proceso continuó conservando el historial.
- Los avisos de Node.js 20 y Ubuntu runner eran avisos de mantenimiento, no la causa de ese fallo.

## Registro de intervenciones

### 2026-10-20 — Inicio de integración de métricas Google

- Motivo: incorporar al tablero existente métricas de GA4 y Search Console, evitando la copia manual de los informes de Site Kit.
- Rama de trabajo: `feature/google-metrics-and-project-log`, creada desde `main`.
- Inspección: se verificaron `vercel.json`, `api/redes.js`, `.github/workflows/actualizar.yml` y `scripts/armar_publico.py`.
- Hallazgo: el sitio es estático salvo las funciones bajo `api/`; por ello, la integración debe consultar las APIs desde una función de servidor y no exponer credenciales en el navegador.
- Cambios y pruebas de esta rama se anotarán debajo a medida que se completen.

## Estado actual y próximos pasos

- [x] Corregir el doble `.decode("utf-8")` en el generador público.
- [x] Añadir una API de servidor que consulte GA4 y Search Console con credenciales de entorno.
- [x] Añadir una sección Google al tablero que muestre el estado de configuración, tráfico, búsquedas y páginas principales.
- [x] Documentar variables de entorno y permisos mínimos necesarios.
- [ ] Ejecutar comprobaciones estáticas y pruebas del generador.
- [ ] Desplegar y validar con credenciales reales; mientras no se configuren las variables en Vercel, la conexión se considera pendiente.
- [ ] Registrar los resultados de CI y URL de despliegue cuando existan.

## Protocolo para la siguiente IA o desarrollador

1. Leer este archivo completo y revisar los últimos commits de la rama activa.
2. Comprobar `git status`/estado de la rama antes de modificar archivos.
3. Revisar los datos históricos existentes antes de ejecutar procesos que los escriban.
4. No cambiar los datos de noticias/redes para resolver una falla de interfaz o API.
5. Actualizar esta bitácora con fecha, archivos, motivo, pruebas, resultados y pendientes en el mismo cambio que modifica el proyecto.


### 2026-10-20 — Implementación inicial en rama de trabajo

Archivos creados/modificados:
- `api/google-metrics.js` (commits `f1dc7e51ba21303191d3298df73a683304d8bcc5`, `da60627cb043e75cc53321d61beb48889f24124a`, `0361234ade0399526dc62983b0dc957b8e6b1988`): endpoint GET de servidor con JWT firmado para cuenta de servicio, consultas de GA4 y Search Console, rango máximo de 90 días, informes separados para evitar sumar usuarios duplicados a través de dimensiones y totales completos de Search Console. Respuestas de configuración pendiente y error son explícitas.
- `scripts/armar_publico.py` (commits `7a3635d338f5ce476b16e0fa48dae1f539372fb0`, `6eba9f232039b129a3b59b86d186ca25cba73a3d`): eliminada la segunda llamada a `.decode("utf-8")`; se añadió pestaña Google en la plantilla embebida, con filtros de fechas, KPIs, páginas principales, canales, dispositivos, consultas y páginas de Search Console.
- `docs/GOOGLE_METRICS.md` (commit `fe1efa48d70aeac9082db4742c56de275e586ddd`): pasos de configuración, permisos de solo lectura y variables de entorno.
- `BITACORA.md` (commit inicial `a6fc8cf23c5f5a3b389fa59e56c5f8856c436bc9`): este registro y protocolo de continuidad.

Validaciones estáticas hechas durante edición:
- Se comprobó que la plantilla incluye la pestaña `Google`, la llamada a `/api/google-metrics` y el despachador `google: drawGoogle`.
- Se comprobó que el generador ya no contiene el doble `.decode("utf-8")`.
- Se corrigió la tarjeta de clics/impresiones para que use los totales de Search Console, no la suma parcial de las 25 consultas principales.
- Estas comprobaciones son inspecciones estáticas; todavía NO equivalen a una ejecución de Python/Node, una ejecución de GitHub Actions ni una validación con las APIs reales.

Configuración externa pendiente:
- Variables de Vercel: `GOOGLE_SERVICE_ACCOUNT_JSON`, `GA4_PROPERTY_ID`, `GSC_SITE_URL`.
- Dar acceso de lectura al correo de la cuenta de servicio en GA4 y Search Console.
- Hasta configurar esas variables y permisos, la pestaña debe mostrar “Pendiente de configuración”; no afirmar que los datos reales ya están conectados.

Próxima acción:
- Abrir PR desde `feature/google-metrics-and-project-log` hacia `main` para revisar los cambios sin escribir directamente sobre `main`.
- Antes de publicar, ejecutar pruebas del generador y comprobar los endpoints en el despliegue de Vercel.


### 2026-10-20 — Pull request y estado de validación

- PR abierto: https://github.com/ACJ2026/redes-jusnoticias/pull/2
- Rama: `feature/google-metrics-and-project-log`; base `main`.
- HEAD inspeccionado antes de esta actualización de bitácora: `2d525ea4fc4861203f3a70a16059b2bb3592772b`.
- Comparación con `main`: 8 commits por delante, 0 por detrás; 4 archivos cambiados (BITACORA.md, api/google-metrics.js, docs/GOOGLE_METRICS.md, scripts/armar_publico.py).
- GitHub Actions: ejecución `39433106427`, job `pruebas-historial`, resultado `success`. Esto valida las pruebas de regresión del historial, no la API nueva ni el generador completo.
- Checks de Vercel para el commit inspeccionado informaron `failure` en ambos proyectos (`redes-jusnoticias` y `redes-jusnoticias-67i7`). No se pudo obtener el detalle del log desde la herramienta disponible; causa no determinada. No marcar despliegue como exitoso.
- El PR sigue abierto y sin merge. No modificar `main` ni afirmar que el cambio está publicado hasta resolver los checks y contar con aprobación explícita para integrar.
- El endpoint y la pestaña están preparados para informar “Pendiente de configuración” si faltan las variables; los datos reales de Google aún requieren configuración externa.


### 2026-10-20 — Refactor de plantilla (respuesta a revisión de DeepSeek)

- Extraído el HTML completo (incluida la pestaña Google añadida en esta rama) desde el Base64 de `scripts/armar_publico.py` a `templates/tablero.html`.
- El generador ahora carga la plantilla con `Path(__file__).resolve().parent.parent / "templates" / "tablero.html"` y `read_text(encoding="utf-8")`; se elimina la dependencia de Base64 para el HTML.
- Se conserva el marcador único `/*DATOS*/` para inyectar el JSON serializado de datos.
- Validación de transformación: plantilla decodificada desde el blob anterior (47129 caracteres), marcador encontrado una vez; el cambio se hizo solo en `feature/google-metrics-and-project-log`, no en `main`.
- Pendiente obligatorio: ejecutar pruebas reales del generador y comprobar el resultado de GitHub Actions/Vercel. No afirmar que la actualización de medios ni la integración Google estén operativas hasta que pasen.


### 2026-10-20 — Verificación posterior al merge y preparación de PR del refactor

- Se verificó que la PR #2 está cerrada con merge y que el commit de producción registrado es `304e7e09c6ced968fc1867a50eb5b152cef70714`. Los checks de Vercel consultados para ese commit figuran `success`; esto acredita el estado de esos checks, no una prueba funcional de todo el tablero.
- Se confirmó por comparación de refs que `main` no contiene todavía la extracción a `templates/tablero.html`; la rama de trabajo está 3 commits por delante y 1 por detrás de `main`. El cambio del refactor sigue separado de producción.
- Validaciones estáticas ejecutadas sobre los archivos versionados en la rama: JSON válido en `data/notas2.json` (279 registros), `data/rep2.json` (1192), `data/redes2.json` (285), `data/canales.json` (6) y `data/medios.json` (64); plantilla de 47.129 caracteres; marcador `/*DATOS*/` presente exactamente una vez; generador referencia la plantilla externa; serialización mantiene el escape de `</`; pestaña Google y endpoint presentes.
- Se revisó `.github/workflows/actualizar.yml`: antes de copiar el resultado nuevo a `data/rep2.json`, ejecuta `scripts/verificar_historial.py` contra el historial anterior y los nuevos datos. No se ha ejecutado todavía el generador Python real en un entorno local ni una prueba real contra Google/Vercel; no marcar esos puntos como completos.
- Los despliegues Preview identificados como `Blocked` no se pudieron inspeccionar desde las herramientas disponibles: las páginas privadas de Vercel no son accesibles desde esta sesión. La causa queda **sin determinar**. No se cambiaron permisos, protección ni membresías.
- Próximo paso de revisión: abrir una PR nueva para el refactor, dado que la PR #2 ya se fusionó antes de estos commits. La integración a `main` queda pendiente de aprobación explícita y de revisar los checks/resultados.


### 2026-10-20 — Investigación de la falla de generación en GitHub Actions

- Se consultó la lista de ejecuciones de GitHub Actions y el log del job `actualizar`.
- El run `39430700181` (evento `schedule`, commit `1a3c22ba`, iniciado a las 13:28:34 UTC) terminó en `failure`: el paso `Revisar medios y Google Noticias` terminó correctamente y falló `Armar versión pública` con `AttributeError: 'str' object has no attribute 'decode'`. El paso `Guardar` no se ejecutó. URL: https://github.com/ACJ2026/redes-jusnoticias/actions/runs/39430700181
- También falló el run `39428259025` (push, commit `1a3c22ba`) con el mismo error, antes de la integración de la corrección de la PR #2.
- Verificación del archivo actual en `main`: `scripts/armar_publico.py` contiene una sola llamada a `.decode("utf-8")`; no corresponde abrir otra PR para repetir ese arreglo.
- El commit de producción `304e7e09c6ced968fc1867a50eb5b152cef70714` tiene los dos checks de Vercel en `success`, pero esos checks no prueban la ejecución del workflow de actualización.
- La última ejecución de actualización disponible en el historial consultado es anterior al merge de la corrección. No se encontró aún una ejecución posterior que demuestre que el generador termina correctamente con el código corregido. Por tanto, la corrección está presente en `main`, pero su verificación de extremo a extremo sigue pendiente.
- El run `39435202604` de `Pruebas de regresión del historial` en la rama de la PR #3 terminó en `success`; valida esa suite, no el generador completo.
- Diagnóstico de previews Vercel `Blocked`: sigue sin confirmarse la causa, porque no se dispone del detalle privado del deployment. No se modificaron permisos ni protecciones.
- Próxima verificación: comprobar el resultado del próximo run de `actualizar` posterior al merge; si no se inicia automáticamente, ejecutarlo manualmente desde GitHub Actions con modo `completo` y revisar los logs antes de considerar validada la generación. No sobrescribir datos históricos ni afirmar éxito sin un run verde.


## 21/10/2026 — Relevancia de repercusiones y sección territorial

- Se retiró temporalmente de la versión pública la tarjeta «Distribución por localidad» y su lógica asociada. No se publicarán cifras territoriales hasta contar con localidades verificadas y registros enlazados con publicaciones originales comprobables.
- Se endureció la asignación automática de resultados de Google Noticias: además de las validaciones existentes, exige al menos dos coincidencias de título que no sean términos temáticos amplios. Compartir únicamente expresiones genéricas como «mujeres rurales» ya no basta para asociar una noticia a una nota de JusNoticias.
- No se modificaron ni eliminaron filas del historial de repercusiones. Los cambios de código están en la rama `fix/relevancia-territorio`; quedan sujetos a revisión y despliegue.
- Se validó la sintaxis JavaScript de las tres plantillas/salidas HTML modificadas y se confirmó que ya no quedan referencias a la tarjeta territorial retirada.


## 21/10/2026 — Corrección de coincidencias históricas sobre mujeres rurales

- Se revisó la nota 14851, «El Poder Judicial presenta su campaña audiovisual sobre mujeres rurales».
- Se marcaron como **Baja / relación no verificada** 17 registros procedentes de Google Noticias que coincidían por temática, incluidos Caracol Radio y Radio Sintonía. Se conservaron los enlaces y las filas para auditoría; al tener confianza baja, quedan excluidos de las cifras de publicaciones confirmadas.
- Se incorporó una regla permanente en `scripts/actualizar.py` para que esas asociaciones históricas no vuelvan a contarse como confirmadas tras consolidar el historial.
- Se sincronizaron `data/rep2.json`, `publico/index.html` y `publico/tablero_publico.html`, y se agregó una prueba de regresión.
- Validación realizada: 17/17 registros identificados en el HTML público y el JSON fuente figuran con confianza Baja; ambos HTML están sincronizados y el JavaScript público pasa validación de sintaxis. La URL pública no pudo verificarse desde esta sesión; queda pendiente confirmar que Cloudflare haya desplegado la actualización.


## 21/10/2026 — Incidente repetido: portada pública con indicadores «—»

**Síntoma**
- En `https://jusnoticias.pages.dev/`, la portada volvió a mostrar guiones en el período y los tres indicadores, y el acceso al tablero no respondía.

**Causa raíz**
- La plantilla vigente `templates/tablero.html` esperaba un objeto JSON con las claves `notas`, `repercusion`, `redes`, `canales`, `medios`, `actualizado` y `datos_actualizados`.
- Los archivos publicados `publico/index.html` y `publico/tablero_publico.html` seguían conteniendo un array antiguo de repercusiones, no el objeto esperado. Al ejecutar `D.notas.map(...)`/operaciones equivalentes sobre esa estructura, el JavaScript fallaba durante la inicialización antes de actualizar la portada y registrar el botón de entrada.
- El workflow de actualización solo se disparaba por cambios en `scripts/actualizar.py` o `data/fuentes_descubiertas.json`; no se ejecutaba al cambiar `templates/tablero.html` o `scripts/armar_publico.py`. La prueba de sincronización ya existente detectaba la diferencia, pero no se ejecutaba porque faltaba un disparador para esos cambios.

**Solución aplicada**
- Regenerados `publico/index.html` y `publico/tablero_publico.html` desde la plantilla actual y los cinco JSON fuente, manteniendo intactos los datos históricos.
- Se añadió `.github/workflows/reconstruir-publico.yml`, dedicado a regenerar, validar y guardar el HTML cuando cambian la plantilla o el generador; no ejecuta el relevamiento ni modifica los históricos.
- Se agregó una prueba que exige la existencia del workflow y verifica que invoque el generador y la suite de regresión.

**Prevención**
- Mantener la prueba `test_plantilla_y_archivos_publicos_estan_sincronizados`: valida que el JSON embebido coincida con los datos fuente y que los dos HTML sean idénticos.
- El workflow de reconstrucción queda disparado por cambios en `templates/tablero.html`, `scripts/armar_publico.py` y la propia prueba de sincronización.
- No considerar resuelto en producción hasta comprobar el deploy de Cloudflare Pages y abrir la portada con los indicadores cargados.

**Verificación de esta intervención**
- Revisión estática: 280 notas, 1.222 repercusiones, 285 registros de redes, 8 canales y 88 medios serializados en la estructura esperada.
- El HTML generado conserva un único marcador de plantilla antes de la sustitución y deja de incrustar el array antiguo.
- **Estado final: resuelto.** El usuario confirmó el 21/10/2026 que la portada volvió a funcionar tras la regeneración de los HTML públicos. Se da por validada la corrección funcional en producción.
- La comprobación automática de GitHub Actions no quedó accesible desde esta sesión; la confirmación funcional del usuario se registra como verificación final.


### 2026-10-21 — Fuentes reales de tráfico y explicación de métricas de búsqueda

- Rama de trabajo: `feature/fuentes-reales-y-ayuda-buscadores`, creada desde `main`; no se modificó `main` ni se declaró un despliegue.
- Se amplió `functions/api/google-metrics.js` para consultar en GA4 las dimensiones reales `sessionSource` y `sessionMedium`, además de sesiones, vistas y usuarios. El endpoint devuelve las fuentes efectivamente registradas, ordenadas por visitas, y una clasificación orientativa en buscador, red social, asistente de IA, otro sitio, acceso directo, origen sin identificar u otra fuente.
- La tabla conserva y muestra la fuente y el medio originales que entrega GA4. Si el tráfico no puede atribuirse, no se asigna a una plataforma por suposición. La API puede tener demora; no equivale a medición en tiempo real segundo a segundo.
- Se incorporó en la plantilla una tabla “Fuentes concretas de las visitas” y traducciones al español para canales y dispositivos. Las tablas de Search Console explican el porcentaje de clics (ejemplo: 50 clics de 1.000 apariciones = 5 %) y que la posición promedio es el lugar medio del resultado, donde 1 es el primer puesto.
- Pendiente: ejecutar pruebas estáticas y de regresión; comprobar el endpoint con credenciales reales; confirmar el resultado en el entorno de Cloudflare Pages. No se considera validada la conexión hasta completar esas pruebas.


### 2026-10-21 — Prueba de acceso a la API REST pública de WordPress

- Se comprobó manualmente que la API REST pública de `https://jusnoticias.juschubut.gov.ar` responde sin iniciar sesión ni modificar WordPress.
- El endpoint de publicaciones con `per_page=100` y campos `id,date,modified,link,title,categories,featured_media` devolvió numerosas entradas en la página 1. La consulta con `page=2` también devolvió registros, incluidos ejemplos publicados entre mayo y agosto de 2026; queda confirmada la paginación básica.
- Campos observados: ID de WordPress, fecha de publicación, fecha de modificación, enlace, título, categorías e ID de imagen destacada. El ID de WordPress es la clave estable recomendada para deduplicar y actualizar notas.
- Observaciones para el integrador: existen entradas con título vacío o compuesto solo por espacios, algunas de categoría `415`; no deben incorporarse como noticias normales sin validación, pero tampoco provocar el borrado de historial. También hay notas con `modified` posterior a `date`; una modificación no debe tratarse como publicación nueva.
- Alcance de la verificación: se confirmó acceso público y consulta de páginas sucesivas. No se comprobó todavía el total de páginas mediante encabezados, ni se ejecutó una integración de extremo a extremo con el recolector, el historial y el HTML público.
- Próximos pasos: revisar cómo el recolector obtiene hoy las notas; integrar WordPress si corresponde como fuente de notas usando paginación completa e ID estable; conservar el historial de repercusiones ante errores o ausencias temporales; agregar pruebas y validar GitHub Actions y Cloudflare Pages antes de declarar la integración operativa.
- Dependencias externas: para esta prueba de lectura pública no se necesita usuario, contraseña, token ni plugin de WordPress. Las métricas de Google Analytics 4/Search Console son una integración distinta y siguen dependiendo de la configuración/credenciales correspondientes en Cloudflare Pages.
- No se modificó WordPress ni se cambiaron datos históricos. Esta anotación se prepara en una rama separada; no implica despliegue ni integración a `main`.


### 2026-10-21 — Cierre de verificación de WordPress y estado de automatizaciones

- Se pasó a revisión y se integró el PR [#34](https://github.com/ACJ2026/redes-jusnoticias/pull/34), que registra la prueba manual de la API REST pública de WordPress. El merge fue confirmado por GitHub con commit `c0fdb2ee0ed17f2179135432ea240793f9aa8fe3`. La bitácora ya forma parte de `main`; el cambio fue documental y no modificó el recolector ni los datos históricos.
- Los workflows de validación del PR #34 terminaron en `success`: [validación del tablero](https://github.com/ACJ2026/redes-jusnoticias/actions/runs/39658653007) y [regresión del historial](https://github.com/ACJ2026/redes-jusnoticias/actions/runs/39658652668).
- El workflow [Reconstruir tablero público](https://github.com/ACJ2026/redes-jusnoticias/actions/runs/39655358080) terminó en `success` para el commit `915c9c65a3ceb885ef342d2d931e0df444e7a308). Esto confirma la generación automatizada del HTML y sus comprobaciones de CI; no prueba por sí solo que las funciones de Google y redes devuelvan datos reales en producción.
- La plantilla fuente tiene el título `Juschubut Noticias`. La verificación directa del dominio público y de los endpoints Pages no pudo completarse desde las herramientas disponibles en esta sesión.
- Pendientes externos: comprobar el despliegue real en Cloudflare Pages y revisar la respuesta de `/api/google-metrics` y `/api/redes` en producción. Para Google se requieren las variables `GOOGLE_SERVICE_ACCOUNT_JSON`, `GA4_PROPERTY_ID` y `GSC_SITE_URL`, más permisos de lectura de la cuenta de servicio. Para redes, revisar los secretos e IDs correspondientes en el entorno Pages.
- No se alteró WordPress, no se reconstruyeron ni borraron registros históricos y no se declaró validación de extremo a extremo.


### 2026-10-22/23 — Ampliación del tablero y del monitoreo (PR #51 a #64)

Todos integrados a `main` con validaciones en verde (salvo lo indicado sobre #64). Sitio: https://jusnoticias.pages.dev

| PR | Fecha (hora argentina) | Qué se hizo |
|---|---|---|
| [#51](https://github.com/ACJ2026/redes-jusnoticias/pull/51) | 22/10 19:07 | Facebook separado por página; canales actualizados. |
| [#52](https://github.com/ACJ2026/redes-jusnoticias/pull/52) | 22/10 19:18 | YouTube: el canal **Poder Judicial del Chubut** es el único canal propio (se quitó "JusNoticias Prensa"). Textos de "Cómo leerlo" actualizados. |
| [#53](https://github.com/ACJ2026/redes-jusnoticias/pull/53) | 22/10 19:57 | Visitas y buscadores: cada página de las tablas de Analytics/Search Console tiene su enlace. |
| [#54](https://github.com/ACJ2026/redes-jusnoticias/pull/54) | 22/10 20:07 | Tarjeta "Dónde se publicaron nuestras notas" (territorio por sede del medio). |
| [#56](https://github.com/ACJ2026/redes-jusnoticias/pull/56) | 22/10 20:08 | Versión celular a tamaño real (meta viewport) y rankings del resumen con enlaces. |
| [#57](https://github.com/ACJ2026/redes-jusnoticias/pull/57) | 22/10 20:12 | Territorio: cada ciudad abre sus medios, cada uno con su enlace. |
| [#55](https://github.com/ACJ2026/redes-jusnoticias/pull/55) | 22/10 20:15 | `data/cuentas_monitoreo.json`: 89 cuentas oficiales de medios en redes, 21 dudosas y compartidos confirmados a mano desde Chrome (solo lectura, sin publicar nada). |
| [#59](https://github.com/ACJ2026/redes-jusnoticias/pull/59) | 22/10 20:24 | Monitoreo ampliado: Bing Noticias además de Google Noticias, medios WordPress descubiertos automáticamente, rotación de dominios descubiertos, filtro de medios extranjeros (`EXTRANJERO`) y unificación de nombres por dominio (`MEDIO_POR_DOMINIO`). |
| [#58](https://github.com/ACJ2026/redes-jusnoticias/pull/58) | 22/10 20:25 | Sección "Quién compartió nuestras notas en redes" + `functions/api/compartidos.js` (Instagram business_discovery y búsqueda en YouTube). |
| [#60](https://github.com/ACJ2026/redes-jusnoticias/pull/60) | 22/10 23:03 | Generador de infografías: cuestionario previo (período o nota, datos, formato Instagram/historia/X, título), vista previa idéntica a la exportación, descarga PNG y texto alternativo. La descarga no funciona dentro del artifact de Claude: usar jusnoticias.pages.dev. |
| [#61](https://github.com/ACJ2026/redes-jusnoticias/pull/61) | 23/10 07:57 | Botones de acción destacados (consultar, buscar, generar, descargar). |
| [#62](https://github.com/ACJ2026/redes-jusnoticias/pull/62) | 23/10 08:25 | Una sola fecha visible: "Datos actualizados al … (hora argentina)". |
| [#63](https://github.com/ACJ2026/redes-jusnoticias/pull/63) | 23/10 08:53 | (rama `mejora/resumen-fecha-unica`) Fecha unificada al pie del tablero. |
| [#64](https://github.com/ACJ2026/redes-jusnoticias/pull/64) | 23/10 09:13 | Título de la nota destacado antes del enlace externo. Cambió el texto de la fecha a "Última actualización del relevamiento:" sin actualizar dos pruebas: `validar` y `reconstruir` quedaron en rojo en `main` (commit `3d98fe5`). Se corrige en la entrada siguiente. |

**Reglas acordadas con el usuario en estas sesiones**
- Todo medio, cuenta, publicación o nota que se muestre lleva su enlace.
- Desde el 23/10, Claude mergea automáticamente sus propios PR cuando pasan `validar`, `pruebas-historial` y Cloudflare Pages y no hay conflictos, y avisa en una línea. Excepción: cambios en la lógica de datos (por ejemplo el PR #65) se presentan para revisión antes de fusionar.
- Nunca borrar filas del historial; siempre combinar.
- No mostrar ni escribir valores de tokens o claves; el usuario carga las credenciales.
- No hacer compras (créditos de la API de X: decisión del usuario).

**Sincronización programada:** tarea `trig_01LregLCh1KHPhZLRa9MKhBo` (cada 2 h, 08:25–20:25 hora argentina). Corridas del 22/10 20:35 (1.236 filas) y 23/10 08:35 (1.281 filas): sin notas nuevas; se actualizaron el tablero interno (https://claude.ai/artifact/Xdyyf8Y5c1jXh5qLWkR2JW) y el público (https://claude.ai/artifact/M9EJxQHCUWKkcg2Y2ZC784).

**Pendientes de verificación en producción**
- Botón "Buscar ahora en Instagram y YouTube": nunca se probó con credenciales reales de Meta.
- Analytics/Search Console: el usuario cargó las credenciales y se redesplegó; falta confirmar que devuelve datos.


### 2026-10-23 — Pruebas alineadas con el texto de fecha del #64

- Se ajustaron dos aserciones de `tests/test_tablero_publico.py` al texto vigente ("Última actualización del relevamiento:" y "las métricas de redes y Google se consultan por separado"). No cambia la plantilla ni los datos.
- Mismo ajuste incluido en el PR #65 (commit `d4d06d8`); al mergear ambos no hay conflicto.


### 2026-10-23 — Identidad de publicaciones por URL e inventario único de medios (PR #65)

- PR: https://github.com/ACJ2026/redes-jusnoticias/pull/65 — rama `claude/identidad-publicaciones`. Vista previa: https://claude-identidad-publicacion.jusnoticias.pages.dev
- Pedido del usuario (con criterio sugerido por GPT): trabajar en rama nueva, normalizar URLs, no perder historial ni regenerar `rep2`/`medios` de forma destructiva, probar y **presentar el diff para revisión antes de fusionar o desplegar**. No se mergea automáticamente.

**Antes**
- Identidad por par (nota, medio): un segundo artículo del mismo medio sobre la misma nota se descartaba en silencio.
- A veces quedaba el enlace de Google Noticias en vez del enlace al medio.
- El verificador de historial solo controlaba pares.
- `medios.json` → "notas" contaba filas.
- Datos de cada medio repartidos entre `fuentes_descubiertas.json`, `cuentas_monitoreo.json` y la tabla `localidadMedio` de la plantilla.

**Ahora**
- `scripts/historial.py`: `normalizar_url` (http/https, www, barra final, fragmento, utm/fbclid/gclid, AMP), `deduplicar_publicaciones` (una fila por URL directa; enlaces de buscador como `url_alternativas`), `marcar_secundarias` (un artículo confirmado por medio y nota; el resto queda Baja con la marca "otro artículo del mismo medio (por revisar)"). `conservar_historial` y `publicaciones_faltantes` también trabajan por URL.
- `medios.json` → "notas" cuenta notas distintas.
- Nuevo `scripts/armar_inventario.py` → `data/medios_inventario.json`: 94 medios (42 lectura directa, 28 solo buscadores, 22 solo historial, 2 temporalmente no disponibles; 3 grupos de alias unificados; 28 con localidad por verificar; 10 sin dominio). Campos manuales protegidos con `_manual`. Se regenera en `actualizar.yml` después de cada relevamiento.
- El tablero toma la localidad del inventario (`D.localidades`), con `localidadMedio` como respaldo.

**Verificación**
- Pruebas: unittest (62) y node (32) OK; CI del PR en verde (`validar`, `pruebas-historial`, Cloudflare Pages).
- Con los datos actuales, los números visibles del tablero son idénticos entre `main` y la rama (comparación con Playwright, octubre y todo el período).
- Relevamiento real de prueba (workflow temporal, sin guardar datos): filas 1.281 → 1.408; confirmadas 781 → 809. Los 29 pares que pasan a confirmados no son pares nuevos: tenían solo una fila Baja y ahora aparece el artículo correcto en Alta (ej.: Radio 3, código procesal no penal, nota 14725; Mario Vivas honoris causa, nota 14624). 14 artículos quedan "por revisar". Verificador de historial OK.

**Próximas ideas (sin empezar, requieren OK del usuario):** alertas de Google por RSS, prueba de GDELT, canales de YouTube de radios y TV, revisión manual mensual por muestreo, logo en infografías, ficha de nota en A4/PDF.


### 2026-10-23 — Cierre del PR #65 y auditoría de PR abiertos

- El usuario revisó y autorizó el PR #65; se integró a `main` (squash `e9e0ec9`) con `validar`, `pruebas-historial` y Cloudflare Pages en verde y sin conflictos. Desde el próximo relevamiento rigen la identidad por URL, las publicaciones "por revisar" y el inventario `data/medios_inventario.json`.
- Aclaración sobre alias: El Diario Web, Examedia y LM Neuquén son tres medios distintos; cada uno aparecía también con el nombre que asigna Google Noticias (el dominio). Se agrupan porque comparten dominio; las filas de `rep2.json` conservan su nombre original.
- Auditoría (solo lectura) de los PR abiertos de Codex #47, #45, #46, #37, #36, #43 y #44 contra `main`: seis tienen conflictos (solo #36 entra limpio). Recomendación entregada: cerrar con explicación #46 y #43 (rescatando IDs de páginas e información de X/TikTok), extraer de #37 los listados en vivo de Instagram y YouTube (ojo: su handle por defecto es el canal retirado `@jusnoticiasprensa2865`), actualizar #47 sin X (consulta cada 5 min), #36 con datos vigentes y #44 tras confirmar que la página pública del canal muestra seguidores, y esperar #45 hasta comprobar si X Analytics permite exportar CSV sin pagar.
- El usuario decidió que GPT/Codex se encarga de esos siete PR. Regla sugerida para ambos asistentes: leer esta bitácora, revisar `main`, ramas y PR abiertos, no trabajar sobre `main`, comparar con lo integrado y ejecutar `python3 -m unittest discover -s tests` antes de proponer un merge; no mergear con pruebas en rojo.


### 2026-10-23 — Enlaces directos de publicaciones y botón «Buscar ahora» (PR #69)

- Se corrigió el criterio de enlaces: el posteo de una cuenta de redes solo se enlaza como publicación cuando existe una URL directa guardada. La nota oficial de JusNoticias y la página/perfil general del medio son referencias distintas; no se presentan como si fueran el post compartido.
- En las filas históricas sin URL directa, Facebook y TikTok ofrecen una búsqueda asistida, rotulada explícitamente como pendiente de verificar. Esa búsqueda no se confunde con una publicación confirmada ni importa resultados automáticamente. Cuando no hay URL directa ni una búsqueda asistida aplicable, se indica que falta verificar el enlace.
- La tabla «Quién compartió nuestras notas en redes» incluye Facebook, Instagram, YouTube y TikTok (sin X, por decisión del usuario), separa el enlace a la publicación concreta del enlace a la nota de JusNoticias y muestra enlaces directos cuando están guardados.
- Se conserva el botón «Buscar ahora»: llama a `/api/compartidos`, ejecuta las búsquedas automáticas de Instagram y YouTube, informa errores por fuente y prepara búsquedas asistidas para Facebook y TikTok. No se amplían los permisos de API ni se simula una importación automática.
- Auditoría del historial leído en esta rama: `data/redes2.json` contiene 285 registros; 18 son de otras cuentas y ninguno de esos 18 tiene URL directa guardada. Por eso el código no puede reconstruir los enlaces antiguos a publicaciones concretas sin volver a localizarlas y verificarlas. No se inventaron URLs ni se reescribió el historial.
- Pruebas actualizadas para exigir esta separación entre enlace directo y búsqueda asistida. Falta confirmar el resultado de CI y probar «Buscar ahora» en Preview con credenciales reales; esta intervención no despliega a producción.


### 2026-10-23 — Enlaces a las notas publicadas por los medios (continuación del PR #69)

- La tabla de «Quién compartió nuestras notas en redes» ahora separa tres destinos: el post social directo, la nota publicada en el sitio del medio y la nota original de JusNoticias.
- Se añadieron a `data/redes2.json` campos `url_sitio` para ocho registros con enlaces de artículos del mismo medio verificados: Canal 12 Web, Canal 4 Esquel, Del Mar Digital (dos notas), El Comodorense, Diario Jornada, Comodoro 24 y FM Bahía Engaño. Estos enlaces corresponden a artículos en sus sitios web; no se etiquetan como posteos de Facebook.
- Si no hay enlace directo guardado al sitio del medio, la tabla ofrece una búsqueda web marcada como pendiente de verificar. Se excluyen enlaces de Google News RSS como si fueran la nota directa del medio.
- Se corrigió el alcance de la función que resuelve el ID de la nota para que la tabla pueda dibujarse sin una referencia fuera de ámbito.
- El historial todavía no contiene URL directas de los posteos sociales para los 17 registros históricos de Facebook ni para el registro de X (X queda excluido del panel por decisión del usuario). Los posteos directos de Facebook no se han podido confirmar con la búsqueda web; la tabla ofrece búsquedas asistidas en lugar de inventar enlaces. El artículo del sitio web del medio se conserva como una fuente distinta.
- Se actualizan las pruebas para la nueva columna, las URL de sitio y las búsquedas pendientes. Se regeneraron `publico/index.html` y `publico/tablero_publico.html` desde la plantilla y los datos, y se comprobó que ambas copias coinciden. La ejecución de CI anterior había fallado únicamente en la prueba de sincronización antes de regenerar estos archivos; los workflows no devolvieron aún una ejecución asociada al SHA más reciente. Sigue pendiente probar «Buscar ahora» en Preview con credenciales reales. No se desplegó a producción.


### 2026-10-23 — Actualización coordinada de estadísticas y corrección de disparadores (PR #78 y seguimiento)

- Incidencia: las secciones estadísticas podían conservar sus cifras cuando no aparecían nuevas publicaciones; además, el workflow de relevamiento no se disparaba ante todos los cambios relevantes de código/datos.
- PR #78 se integró a `main`: amplió los disparadores del workflow `.github/workflows/actualizar.yml`. Revisión posterior detectó que incluir archivos generados por el propio relevamiento (`data/rep2.json`, `data/notas2.json`, `data/medios.json`, inventario y sello de fecha) como disparadores de ese mismo workflow podía provocar ejecuciones repetidas.
- Seguimiento en la rama `fix/dashboard-refresh-loop-and-log`: el workflow de relevamiento queda limitado a cambios del recolector, el inventariador, el propio workflow y la configuración de fuentes. Conserva el cron de cada dos horas y reconstruye el tablero en la misma ejecución que procesa el monitoreo.
- El workflow independiente `.github/workflows/reconstruir-publico.yml` se amplía para reconstruir el HTML cuando cambian los JSON de entrada, el inventario, las cuentas monitoreadas o `data/actualizado.txt`. Como no escucha cambios en los HTML generados, evita un bucle de reconstrucción.
- Se agregaron pruebas para exigir que los cambios de datos regeneren el tablero y que los datos generados no disparen un nuevo relevamiento.
- No se modificaron cifras históricas ni se fabricaron publicaciones. Si el barrido no encuentra cambios, las cantidades pueden seguir iguales; la fecha solo debe avanzar cuando el relevamiento haya terminado correctamente.
- Estado: PR #78 y el seguimiento PR #81 están integrados en `main`. En PR #81, las pruebas de regresión del historial y el workflow `Validar tablero y fuentes de tráfico` terminaron en `success` (run `39993799502` y `39993799358`). La revisión de código confirmó que los datos generados ya no disparan otro relevamiento y que los cambios de datos activan la reconstrucción pública. Sigue pendiente comprobar una ejecución completa del relevamiento posterior al cambio y confirmar que la web pública refleja el resultado; no se declara validación de extremo a extremo ni despliegue confirmado.

- Estado: PR #78 está integrado. Este seguimiento queda sujeto a CI y revisión antes de integrarse. Aún falta comprobar una ejecución completa posterior al cambio y confirmar que la web pública refleja el resultado; no se declara validación de extremo a extremo ni despliegue confirmado.

### 2026-10-23 (tarde) — Cobertura del recolector: no perder medios que difundieron nuestras notas

**Origen.** El usuario comparó una búsqueda de Google sobre la nota 14873 (homeschooling, Puerto Madryn) con lo que tenía el tablero. Faltaban ADN Sur y Comodoro 24 (que se leen directo), FM de la Cordillera y Madryn Urbana (no registrados), un segundo artículo de Vivo Trelew y publicaciones en redes de otros medios (Jornada en Instagram, FM Tropical en Facebook, El Caletense en Instagram, entrevista de LU20 en YouTube). Causa de fondo: el recolector comparaba **solo títulos** y descartaba sin leer los artículos con título reescrito. No era una caída: era un límite de diseño presente desde el inicio. Lección registrada: probar cada cambio del recolector contra una búsqueda real antes de presentarlo.

**PR [#70](https://github.com/ACJ2026/redes-jusnoticias/pull/70)** (mergeado tras revisión del usuario)
- Segunda oportunidad por texto: los títulos «cerca» del umbral se leen y se aceptan solo con evidencia fuerte (copia, reescritura o mención de JusNoticias). La primera versión (3+ frases en común) sumaba 108 coincidencias dudosas y se endureció.
- Se agregaron FM de la Cordillera y Madryn Urbana a `data/fuentes_descubiertas.json`; son WordPress y pasan a lectura directa.
- Primera aplicación real (corrida manual 13:15): 1.453 publicaciones, 840 confirmadas, 35 encontradas por texto. La corrida posterior al merge chocó con una corrida programada y no guardó (comportamiento seguro, sin pérdida); se relanzó a mano.

**PR [#76](https://github.com/ACJ2026/redes-jusnoticias/pull/76)** (mergeado tras revisión del usuario)
- Lectura del texto de todo lo publicado en los últimos 10 días por los sitios WordPress y por ADN Sur/EQS (hasta 200 por corrida, primero lo más nuevo). Cada artículo se lee una sola vez: `data/textos_revisados.json` (revisados + candidatos por datos).
- Dos criterios: frases iguales (20 %+ → confirmado) y datos poco comunes coincidentes ponderados por rareza (25 %+ → «por revisar», no suma).
- Filtro de notas genéricas: más de 4 candidatos por datos para una nota en la ventana → se omiten (en el diagnóstico, «Octubre Rosa» generaba ~40 falsos).
- Cada candidato guarda `motivo` (frases en común, puntaje y palabras coincidentes).
- Tercera frase de búsqueda en Google Noticias: una cita textual de la nota o su tercera oración.
- Revisión manual: `data/revision_manual.json` confirma o descarta por enlace, nunca borra filas y registra en la fila `revision_manual` (decisión, quién, fecha, motivo).
- Prueba real: 8.599 artículos leídos; confirmadas 812 → 838; apareció el artículo de Comodoro 24 sobre la nota 14873. La primera corrida tarda ~40 min; las siguientes, lo habitual.
- Límite conocido: el artículo de ADN Sur sobre la nota 14873 todavía no se detectó (su título comparte una sola palabra larga con la nota).

**PR [#77](https://github.com/ACJ2026/redes-jusnoticias/pull/77)** (mergeado tras revisión del usuario)
- Las fuentes por índice (ADN Sur, EQS, La Opinión Austral, LU17, La Tecla, ABC Diario, El Extremo Sur, La Vanguardia) ya no se declaran «Revisión completa» si su índice no respondió: figuran como «Sin datos: el índice del sitio no respondió».
- `data/estado_medios.json`: última revisión correcta, último fallo, fallos seguidos y alerta (lectura directa sin revisión correcta en más de 24 h). El tablero lo muestra en Guía → Inventario de medios.

**Decisiones del usuario**
- Seguir el criterio de GPT: ampliar la detección pero contar solo lo verificable; umbral bajo solo para «por revisar»; nada se aprueba automáticamente como reescritura.
- Los resultados de Google Noticias encontrados por frase de la nota **siguen contando** como confianza media por ahora (aunque a veces solo haya enlace de Google).
- Los 7 PR viejos de Codex (#36, #37, #43–#47) los resuelve GPT/Codex directamente; la auditoría y la regla de trabajo quedaron en la entrada anterior.
- «Amolkair» (sugerencia de la IA de Google) no corresponde a ninguna nota: se descartó.

**No se puede automatizar (se informó al usuario):** cobertura del 100 %; placas (imágenes) en redes de otros medios; publicaciones de Facebook de terceros con las credenciales actuales; formulario de carga manual en el sitio estático (requeriría desarrollo aparte).

**Pendientes**
- Verificar las corridas posteriores a #76 y #77 y que `data/textos_revisados.json` y `data/estado_medios.json` se guarden.
- Revisar en unas semanas la calidad de los «por revisar» por datos para decidir si alguno pasa a contar.
- Seguir si ADN Sur 14873 aparece cuando se complete la lectura de su sitemap.
- Pendientes previos sin cambios: botón de Instagram/YouTube con credenciales reales de Meta, datos de Google Analytics/Search Console, 28 localidades por verificar, decisión sobre X (exportar CSV de X Analytics sin pagar).


### 2026-10-23 (cierre) — Primera corrida con lectura de texto completo y arreglo de pruebas (PR #83)

- La corrida posterior a #76 falló en las regresiones y no guardó: dos pruebas agregadas hoy (`test_enlaces_directos_verificados_quedan_asociados_a_sus_registros` y `test_enlace_directo_el_patagonico_peugeot`) buscaban filas por su clave `pN`, que se renumera en cada relevamiento; al sumarse publicaciones, las claves se corrieron. **PR [#83](https://github.com/ACJ2026/redes-jusnoticias/pull/83)**: las pruebas buscan por nota y medio (y por URL en El Patagónico). Regla: **no identificar filas de `rep2.json` por su clave `pN`**.
- También se cerró sin mergear el #80 (reversión de #78) porque #81 de GPT resolvió los disparadores del workflow.
- Corrida manual de las 14:26 (17 min): guardó correctamente. 284 notas, 1.464 publicaciones, 844 confirmadas; 37 confirmadas por texto y 9 «por revisar» por coincidencia de datos (cada una con su `motivo`). `data/textos_revisados.json` con 8.627 artículos leídos; `data/estado_medios.json` creado.
- Primera auditoría de medios: en alerta Atento Chubut, El Diario Web, El Extremo Sur, LU17, Metadata Noticias y Rio Negro (fallaron en esta corrida y no tienen revisión correcta registrada aún; revisar si persiste).
- Nota 14913 (Panigadi, 23/10): Canal 12 (confirmada), El Chubut (media) y Cholila Online (por revisar). Nota 14873: Comodoro 24 entra «por revisar» por datos (39 %).
- Tableros de Claude sincronizados (interno: repercusión v25, medios v24; público v26).


### 2026-10-24 — PR #85: lenguaje simple y ayuda por sección del tablero

- Se fusionó el PR [#85](https://github.com/ACJ2026/redes-jusnoticias/pull/85) en `main` mediante squash. Commit de merge: `7a39687128e55e8c2521a42ebc4ae351060a8849`. HEAD de la rama del PR: `cd4f3b4a85565212f3b0c904c4058fe7bbc2c912`.
- Cambios: `templates/tablero.html` incorpora ayudas breves y opcionales en Resumen, Medios, Notas, Redes, Google y Guía; se aclaran los estados «Verificada» y «A verificar» y se explican límites de interpretación de métricas. Se actualiza `docs/MANUAL_TABLERO.md` y se agrega la prueba `test_ayuda_breve_en_cada_seccion_del_tablero` en `tests/test_tablero_publico.py`.
- CI del PR: aprobados «Pruebas de regresión del historial» y «Validar tablero y fuentes de tráfico». Vista previa de Cloudflare Pages informada como exitosa para el commit del PR: https://2a0f20c7.jusnoticias.pages.dev/.
- Alcance de la verificación: se confirmó que el cambio quedó en `main`; no se modificaron datos históricos. La vista previa fue desplegada, pero no se confirmó desde esta sesión un despliegue de producción posterior al merge ni una prueba visual/interactiva en móvil. No declarar esos puntos como verificados.
- Próximo paso: comprobar el despliegue de producción de Cloudflare Pages y abrir el tablero en móvil para revisar presentación y funcionamiento.


### 2026-10-24 — Corrección de lectura móvil de la tabla de notas

- La revisión de producción mostró que la explicación larga seguía visible y que la tabla conservaba el desplazamiento horizontal en celular. El PR #85 había agregado ayudas desplegables, pero no había reemplazado ese párrafo ni cambiado el diseño móvil de la tabla.
- En la rama `fix/tabla-notas-movil-ayuda-boton`, se reemplaza el texto largo por una explicación breve y el botón «Cómo leer esta tabla», que abre un diálogo con definiciones claras. En pantallas pequeñas, la tabla de notas pasa a fichas con etiquetas por dato; el resto de las tablas conserva su comportamiento actual.
- Se agregan etiquetas de celda desde los encabezados y una prueba de regresión para el botón y la vista móvil. Se actualiza el manual.
- No se modifican datos históricos. CI del commit `505e60c9d55a71f8568c908135658b2b4330c1d2`: ambos workflows (`Pruebas de regresión del historial` y `Validar tablero y fuentes de tráfico`) terminaron en success. El primer intento había detectado que una prueba existente requería conservar literalmente la aclaración de Google Noticias; se ajustó el texto y el segundo intento pasó. Despliegue de producción y revisión en celular real pendientes de aprobación e integración.


### 2026-10-24 — Adaptación móvil de todas las tablas

- Se amplía la rama `fix/tabla-notas-movil-ayuda-boton` para que la adaptación móvil cubra todas las tablas del tablero: detalle de notas, medios, redes y Google, además de la tabla principal de notas. En escritorio se conserva la presentación tabular.
- Se agregan etiquetas de dato a las celdas, también cuando las filas se generan o actualizan dinámicamente, y una prueba de regresión que exige la regla general.
- No se modifican archivos de datos históricos. Pendiente: ejecutar y revisar los workflows sobre el nuevo commit, comprobar la vista previa y hacer prueba visual real en celular y escritorio. No declarar producción verificada ni fusionar sin autorización explícita.


### 2026-10-24 — Integración del PR #86

- A pedido del usuario, se integró mediante squash el PR [#86](https://github.com/ACJ2026/redes-jusnoticias/pull/86) en `main`. Commit resultante: `70c7f27b1e0f4b9d0f558ecb150f52f8d2888089`; commit revisado: `56b09399365eac75a89090522d406a720ba244d6`.
- En el commit revisado, los workflows «Pruebas de regresión del historial» (run #481) y «Validar tablero y fuentes de tráfico» (run #225) figuraban como exitosos. No se modificaron datos históricos.
- La integración ya está hecha, pero desde esta sesión no se pudo confirmar el despliegue de producción de Cloudflare Pages ni hacer una prueba visual real en el celular y escritorio. No declarar esos dos puntos como verificados hasta comprobarlos.


### 2026-10-24 — Corrección de textos y pie de actualización

- Motivo: el usuario señaló que «Medios distintos» no es simple y que el pie con la fecha de actualización se superpone al contenido.
- Cambios propuestos en rama `fix/textos-simples-pie-tablero`: se reemplaza el texto visible por «Medios» y se simplifica su explicación; el pie se mantiene en el flujo normal, con separación del contenido, ancho controlado y ajuste de palabras largas para pantallas pequeñas.
- Archivos: `templates/tablero.html`, `docs/MANUAL_TABLERO.md` y `tests/test_tablero_publico.py`. Se agrega prueba automatizada para los textos y reglas de distribución del pie.
- Datos históricos: no modificados.
- Validación pendiente: ejecutar la suite completa, generar los dos HTML públicos, comprobar que plantilla y archivos públicos estén sincronizados y revisar visualmente escritorio y celular. No declarar despliegue de producción hasta verificarlo.


### 2026-10-24 — Detalle de nota en lenguaje simple (PR #90 y siguiente)

- PR [#90](https://github.com/ACJ2026/redes-jusnoticias/pull/90) (fusionado): en celular el pie ya no se superpone (las listas tienen scroll propio y el detalle crece entero) y el detalle de la nota destaca el número de medios.
- El usuario pidió sacar términos técnicos («registradas», «confirmadas», «total de publicaciones»): el detalle ahora muestra solo **«11 medios publicaron esta nota»** en grande y debajo **«Hay 8 más a verificar. Todavía no se cuentan.»** (o «No hay nada pendiente de verificar.»).
- **Regla general: simplificar. Mostrar el dato principal en palabras comunes y no agregar datos sobre datos** (totales intermedios, conteos técnicos, aclaraciones metodológicas en el texto principal). Lo técnico va, si hace falta, en la ayuda desplegable.
- Sin cambios en datos ni detección.


### 2026-10-24 — Número principal = todos los medios, y pasada general de lenguaje simple

- **Pedido del usuario:** el número que importa es el total de medios que publicaron la nota, sumando verificados y a verificar. El desglose va en la ayuda («Cómo leer este tablero»), no en el texto principal.
- **Cambio de conteo (solo en el tablero, no en la detección):** `n_medios` pasa a contar los medios distintos de todas las publicaciones de la nota (verificadas y a verificar); cada medio cuenta una sola vez aunque haya publicado dos veces. Nuevo `n_verificados` = medios verificados. `posibles` pasa a contar **medios** a verificar (antes contaba registros). Ejemplo nota 14913 (Panigadi): 4 medios = Canal 12 y Radio 3 (verificados) + Cholila Online (dos artículos, cuenta una vez) y El Chubut (a verificar).
- Esto afecta la lista de notas, el detalle, los rankings de notas y la infografía. Los KPI del resumen sobre publicaciones siguen separando verificadas y a verificar.
- **Contradice el PR #88 de GPT**, que proponía que el número principal fuera solo de medios confirmados. Ese PR no debe fusionarse tal como está.
- **Lenguaje simple en todo el tablero** (aplicando la regla general de la entrada anterior): se acortaron las explicaciones de Resumen, Medios, Notas, Redes, Visitas y buscadores y la guía rápida; se sacaron las aclaraciones repetidas («no demuestra por sí sola…», «direcciones web registradas», «confianza media o alta»). La metodología técnica queda solo en «Metodología, límites y detalles técnicos».
- Los botones «Cómo leer este tablero» y «Cómo leer esta tabla» pasan a estar destacados como los de infografía.
- Pruebas: se actualizaron las que exigían frases viejas y se agregó la verificación del conteo nuevo.


### 2026-10-24 — Resumen con totales (verificadas + a verificar)

- A pedido del usuario, la frase principal del Resumen, el porcentaje de notas que salieron en otros medios y el gráfico por tema usan el total (verificadas y a verificar), igual que el número de medios por nota (#92).
- «El medio que más notas publicó» se calcula con todas las publicaciones, contando cada nota una vez por medio.
- Los rankings de «Los 5 medios», «Cómo la publican» y «Fuentes que mencionan» siguen con lo verificado, porque dependen de haber leído el texto del medio.
- Efecto en octubre (27 notas): pasa de 63% a 78% de notas; de 64 publicaciones en 29 medios a 186 publicaciones en 68 medios (64 verificadas y 122 a verificar). Buena parte de las «a verificar» son pistas de Google Noticias.


### 2026-10-24 — Un botón de ayuda por sección

- El botón general «Cómo leer este tablero» del encabezado solo explicaba Notas. Se quitó.
- Cada sección (Resumen, Medios, Notas, Redes, Visitas y buscadores) tiene un botón destacado **«Cómo leer esta sección»** que abre su propia explicación corta, en lenguaje simple. Las explicaciones están en `<template id="ayuda-…">` dentro de `templates/tablero.html` y se muestran en el mismo diálogo.
- Se quitaron los desplegables «Qué muestra esta sección» (repetían lo mismo) y el botón «Cómo leer esta tabla» de Notas. La pestaña Guía queda igual.
- Se actualizaron el manual y las pruebas (`test_ayuda_breve_en_cada_seccion_del_tablero` exige el botón y la explicación de cada sección y que no exista el botón general).


## 2026-10-24 — Resolución de publicaciones pendientes y bitácora de decisiones

**Objetivo acordado con el usuario**
- No dejar casos en un estado inconcluso sin motivo, enlace y una salida clara.
- Las coincidencias falsas comprobadas se descartan internamente y no aparecen en el tablero ni en sus contadores.
- Las publicaciones que requieren decisión deben permitir confirmar o descartar, y el tablero debe reflejar la decisión sin duplicar medios.
- El dato principal del resumen debe ser la cantidad de medios que publicaron nuestro contenido.
- Toda intervención y resolución debe quedar en la bitácora.

**Implementación iniciada en la rama `feature/revision-publicaciones-y-bitacora`**
- `functions/api/revisiones.js`: endpoint de lectura y escritura de decisiones con clave secreta, validación de origen, validación de URL y guardado transaccional en D1.
- `migrations/0002_revisiones_publicaciones.sql`: tablas para la decisión vigente por publicación y para conservar cada evento histórico en la bitácora.
- `templates/tablero.html`: carga las decisiones guardadas, muestra el motivo y el enlace, ofrece «Confirmar publicación» y «Descartar coincidencia», solicita el enlace directo si el candidato procede de Google/Bing y prioriza el total de medios.
- `docs/CLOUDFLARE_PAGES.md`: pasos de configuración del servicio.
- `tests/test_tablero_publico.py`: comprobaciones estáticas del circuito y de su seguridad.
- `.github/workflows/validar-tablero.yml`: incorpora la comprobación sintáctica de la nueva API.

**Criterios de seguridad y trazabilidad**
- No se guardan claves en el repositorio ni en el HTML.
- El servidor exige el secreto `REVISIONES_CLAVE`; las escrituras fallan de forma cerrada si falta la clave o la base.
- La decisión vigente se actualiza por nota y URL de origen; cada intervención se agrega por separado a `bitacora_revisiones_publicacion`.
- Las filas con confianza Baja se excluyen de la interfaz y de los contadores; el método «A verificar» no se trata como confirmación.
- Al confirmar, se conserva la URL directa del medio y se evita contar dos veces el mismo medio en la misma nota.

**Pendiente antes de considerar terminado**
- Ejecutar CI de la PR y corregir cualquier fallo.
- Regenerar los HTML públicos desde la plantilla actualizada.
- Configurar en Cloudflare Pages la base D1 independiente `REVISIONES_DB`, ejecutar la migración y guardar `REVISIONES_CLAVE` como secreto. No reutilizar `TIKTOK_AUTH_DB`.
- Probar en el dominio público una confirmación, un descarte, persistencia tras recargar, contadores y bitácora.
- Registrar aquí los enlaces y resultados reales de CI y del despliegue. Hasta entonces, el código preparado no equivale a un circuito operativo en producción.


### Resultado de validación de la PR #97 (24/10/2026)

- PR: https://github.com/ACJ2026/redes-jusnoticias/pull/97
- Commit revisado: `e47b6982d760b5145f5228d40b105eca0e6ad3e5`.
- `Validar tablero y fuentes de tráfico`: **success**, run https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40119403749.
- `Pruebas de regresión del historial`: **success**, run https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40119403773.
- Cloudflare Pages Preview: **deploy successful**, https://bcaa4f94.jusnoticias.pages.dev/ (build del commit `e47b698`).
- La Preview confirma que Cloudflare pudo compilar y desplegar el código estático; no demuestra que el endpoint de decisiones pueda escribir en D1.
- No se pudo comprobar desde las herramientas disponibles la configuración de bindings/secretos de la cuenta Cloudflare. Por eso todavía no se afirma que la API de revisión esté operativa en producción.
- La PR no se considera terminada hasta decidir la integración y completar la configuración segura de `REVISIONES_DB` + `REVISIONES_CLAVE`, seguida de una prueba real de confirmación y descarte.


### Ajuste final de lenguaje y trazabilidad (24/10/2026)

- Se añadió `motivo_error_acceso` a `scripts/verificar_publicaciones.py` para traducir HTTP 401/403, 404, errores 5xx, timeout y fallas de conexión a explicaciones claras, sin exponer solo nombres técnicos de excepciones.
- Cuando la página abre pero la comparación no alcanza, el motivo visible ahora explica que el texto no coincide lo suficiente; los números técnicos quedan en `evidencia_verificacion`.
- Se agregaron pruebas de regresión para los mensajes de error y se amplió la prueba del endpoint para asegurar que las referencias de Google/Bing puedan conservarse como origen sin confundirse con el enlace original del medio.
- El detalle de una nota ya no muestra ni cuenta registros descartados o candidatos sin enlace. Las publicaciones sin enlace utilizable no se presentan como una tarea sin salida.
- Estos últimos cambios requieren que terminen nuevamente las validaciones de la PR. La configuración D1/secreto en Cloudflare sigue siendo el único requisito externo identificado para habilitar las acciones persistentes.


### Cierre de pruebas de código (24/10/2026)

- En la primera ejecución de las nuevas pruebas falló una aserción por diferencia de mayúsculas en el texto esperado, no por un error del verificador. Se corrigió la aserción para coincidir con el mensaje real.
- En el commit `97c7b06c50713f55880c8c933182a6030319c2ab` quedaron en **success** las pruebas del verificador, las regresiones del historial, la validación del tablero y el despliegue Preview de Cloudflare Pages.
- Preview: https://d273a4a6.jusnoticias.pages.dev/
- Las comprobaciones de código y el build de Preview están en verde. Sigue pendiente probar las escrituras reales de `/api/revisiones` con el binding D1 y el secreto de producción, que no se pueden declarar configurados solo por tener un build exitoso.


## Registro posterior a la integración — 24/10/2026

- La PR #97 se integró a `main` mediante squash en el commit `6126163793769f67bec2b3f0c9f442c64d3c9dee`: https://github.com/ACJ2026/redes-jusnoticias/commit/6126163793769f67bec2b3f0c9f442c64d3c9dee
- El workflow `Reconstruir tablero público` terminó en **success**: https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40119763372
- El workflow `Validar tablero y fuentes de tráfico` terminó en **success**: https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40119763329
- Cloudflare Pages reportó despliegue correcto del commit integrado: https://1df8aa23.jusnoticias.pages.dev/ (preview de commit; no equivale por sí solo a probar la API contra D1 de producción).
- El relevamiento real posterior a la integración se inició en https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40119763360 y seguía en curso al registrar esta nota. La fecha de `data/actualizado.txt` todavía era anterior al merge, por lo que no se afirma que el nuevo relevamiento haya terminado.
- Las validaciones automáticas de código están en verde. **La resolución manual persistente aún no puede darse por operativa en producción** hasta verificar el binding D1 `REVISIONES_DB`, ejecutar la migración `0002_revisiones_publicaciones.sql` y configurar el secreto `REVISIONES_CLAVE` en Cloudflare Pages. No se accedió a esos ajustes de cuenta desde las herramientas disponibles.
- No se deben registrar decisiones de prueba sobre publicaciones reales en la base productiva hasta que esa configuración esté hecha y comprobada.


## 2026-10-24 — Fallo de actualización y corrección de conservación histórica

- La ejecución real `40119763360` se detuvo antes de guardar los datos porque `scripts/verificar_historial.py` detectó la desaparición de una publicación de EQS Notas para la nota 14593. La protección evitó que se publicara una actualización incompleta.
- La causa operativa fue que la reconciliación del historial se hacía antes de aplicar los filtros de salida; una publicación histórica podía perderse en una etapa posterior.
- La PR #99 agrega una segunda reconciliación después de los filtros de limpieza y antes de deduplicar, preservando las publicaciones de notas vigentes y excluyendo los falsos positivos históricos explícitos. También incorpora una prueba de regresión del orden de esas operaciones.
- PR #99 integrada en `main` mediante squash: `6cab3341fd7e51a973ccd9cd6955a6143f52a30d`.
- Pruebas de regresión del historial: **success**, https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40132024030.
- Validación del tablero y las fuentes: **success**, https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40132023990.
- La actualización real posterior al arreglo se ejecuta en https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40132056378. No se marcará como exitosa ni se afirmará que se publicaron datos nuevos hasta verificar su conclusión y la fecha en `data/actualizado.txt`.
- La revisión manual persistente continúa condicionada a la configuración en Cloudflare Pages de `REVISIONES_DB` (D1 independiente), la migración `0002_revisiones_publicaciones.sql` y el secreto `REVISIONES_CLAVE`. No se dispone de acceso administrativo a la cuenta Cloudflare desde las herramientas de esta sesión, por lo que ese paso no se registra como realizado.


## 2026-10-25 — Estado de situación y arreglo del fallo de EQS Notas (Claude)

**Estado al 25/10 (antes de este arreglo):** el tablero no guarda datos nuevos desde la corrida del 24/10 12:24 (hora argentina). Fallaron 7 relevamientos seguidos (desde el merge del #95) con el mismo mensaje: «faltan 1 publicaciones históricas… nota_id=14593 | medio=EQS Notas». El control de historial frenó bien el guardado; no se perdieron datos, pero tampoco se publicó nada nuevo.

**Causa encontrada:** `scripts/verificar_publicaciones.py` (agregado en #95) reemplaza la URL de una candidata por la URL final después de abrirla (`fila["url"] = final_url`). Si el medio redirige a otra dirección, la URL anterior desaparece y `verificar_historial.py` —que identifica cada publicación por su URL canónica, también entre `url_alternativas`— la da por perdida. Indicios: la fila de EQS seguía en los datos y el total no cambiaba (1477 antes y después). El arreglo del #99 actuaba en `actualizar.py`, antes del verificador, por eso no alcanzó. (No se pudo abrir el sitio de EQS desde la sesión para ver la redirección exacta.)

**Arreglo:** nueva función `reemplazar_url()` en el verificador: cuando cambia la URL, guarda la anterior en `url_alternativas` (si era un enlace directo y la forma canónica es distinta). Se usa en los dos lugares donde el verificador cambiaba la URL. Pruebas nuevas en `tests/test_verificar_publicaciones.py` con el caso de EQS: con la URL anterior guardada, el control de historial no marca faltantes; sin ella, sí.

**Pendiente: botones de confirmar/descartar (#97).** El código está integrado, pero no funcionan hasta configurar Cloudflare una sola vez (lo hace el usuario o Claude en Chrome desde su cuenta): base D1 nueva → binding `REVISIONES_DB` (Production y Preview) → ejecutar `migrations/0002_revisiones_publicaciones.sql` → secreto `REVISIONES_CLAVE` (clave aleatoria larga, nunca en GitHub ni en el chat) → comprobar que `/api/revisiones` responde JSON y no 503. Pasos en `docs/CLOUDFLARE_PAGES.md`. Hasta probar una confirmación, un descarte y que persistan al recargar, no se consideran operativos.

**Otros pendientes:** PR #94 de GPT abierto (explicación de la verificación); PR #88 de GPT abierto y en contra del criterio de total de medios (#92), no fusionar así; medios sin revisión correcta hace más de 24 h: El Diario Web, El Extremo Sur, LU17, Metadata Noticias, Rio Negro.


## 2026-10-25 — Guardado destrabado y Cloudflare configurado (Claude)

- **Relevamiento destrabado:** después del #101, la corrida [40146580185](https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40146580185) terminó en **success** y guardó datos (commit `f80d208`, `data/actualizado.txt` = 2026-10-25T00:43:57Z; 284 notas, 1.478 publicaciones). Se confirmó la causa: la fila de EQS Notas (nota 14593) quedó con la URL nueva y la anterior `https://www.eqsnotas.com/…` en `url_alternativas`.
- **Cloudflare (hecho por Claude en Chrome desde la cuenta del usuario):** base D1 nueva `jusnoticias-revisiones` con las tablas de `migrations/0002_revisiones_publicaciones.sql`; binding `REVISIONES_DB` en Production y Preview; secreto `REVISIONES_CLAVE` en Production (cargado por el usuario); re-despliegue de producción `main c9ef708` sin errores. `https://jusnoticias.pages.dev/api/revisiones` responde `{"revisiones":[]}`. La base de TikTok no se tocó.
- **Falta probar:** guardar una confirmación y un descarte reales desde el tablero con la clave y comprobar que persistan al recargar. Hasta eso, los botones están conectados pero no probados de punta a punta. En Preview no está la clave, así que ahí no se puede guardar (no afecta producción).
- **Retoque:** el botón «Descartar coincidencia» tenía la clase `ayuda-sec` (la de los botones de ayuda); se quitó para que no se confunda con «Cómo leer esta sección». Prueba agregada.


## 2026-10-25 — Botones de revisión: probados y achicados (Claude)

- **Prueba del usuario:** confirmó que guardar una revisión desde el tablero funciona con la clave (Cloudflare D1 + `REVISIONES_CLAVE` operativo en producción).
- **Problema visual reportado:** los botones quedaban muy grandes y se superponían. Causas: (1) cada fila del detalle tenía 7 celdas y el encabezado 6 («Motivo y enlace» estaba partido en dos), así que el enlace caía bajo «Acción» y los botones en una columna sin título; en celular las etiquetas quedaban corridas; (2) los botones usaban el estilo grande de acción principal y estaban pegados.
- **Arreglo:** motivo y enlace en la misma celda (6 celdas = 6 columnas); botones compactos «Confirmar» (relleno) y «Descartar» (borde), con el texto completo como `title`, apilados con separación en escritorio y uno al lado del otro en celular, ocupando todo el ancho de la ficha.
- **Verificado** con capturas a 1280, 1024, 768, 390 y 320 px: sin superposición, sin botones cortados y sin desplazamiento horizontal. Prueba agregada.

## 2026-10-26 — Analizador común de enlaces de repercusiones

- Se agregó `functions/api/analizar-enlace.js` para analizar enlaces HTTPS de Instagram, Facebook, TikTok, YouTube, X, LinkedIn y sitios web/medios en general. La herramienta intenta leer el título, la descripción y el texto público disponible, y compara ese contenido con el catálogo completo de notas de JusNoticias, no solo con las diez más recientes.
- La sección «Quién compartió nuestras notas en redes» incorpora el campo «Analizar enlace de cualquier red o medio». El resultado muestra la publicación original, las notas candidatas y la evidencia textual. No guarda ni suma una repercusión automáticamente.
- Los estados distinguen coincidencia pendiente de revisión de un fallo de acceso. Si la plataforma exige sesión, bloquea la consulta o no expone texto suficiente, informa que no se pudo verificar; no afirma que la publicación no exista ni que no esté relacionada.
- **Límite explícito:** esto analiza enlaces que se le proporcionan; no es una búsqueda global automática de todas las redes. Tampoco puede confirmar por sí solo contenido que solo aparezca dentro de imágenes, audio o video y no esté expuesto en el texto público. La búsqueda automática por plataforma sigue dependiendo de APIs, permisos y fuentes accesibles.
- Se actualizaron `publico/index.html` y `publico/tablero_publico.html` para que el tablero publicado incluya la herramienta. Se añadieron pruebas estáticas de cobertura y de los estados de verificación. La vista previa de Cloudflare quedó desplegada correctamente para el commit `a00fc37` en https://feature-verificacion-enlaces.jusnoticias.pages.dev. GitHub Actions informó los dos workflows como fallidos, pero los jobs terminaron con `runner_id: 0` y `steps: []`, sin ejecutar los pasos; la suite sigue pendiente de validación real.

## 2026-10-26 — Búsqueda asistida en todas las redes

- Se amplió el bloque de búsqueda asistida para ofrecer enlaces de búsqueda por cada nota en Facebook, Instagram (mediante búsqueda web de publicaciones públicas), TikTok, YouTube, X, LinkedIn y la web general.
- Las búsquedas se muestran como pistas para revisión manual; no se incorporan al conteo de repercusiones ni se presentan como publicaciones verificadas.
- Se sincronizaron los dos HTML públicos y se agregaron pruebas estáticas para los accesos a las siete fuentes.
- La detección automática directa sigue conectada solo a las fuentes que ya cuentan con API y credenciales habilitadas en el proyecto (Instagram y YouTube). Para que Facebook, TikTok, X y LinkedIn se consulten automáticamente se necesitan permisos/API compatibles; los enlaces de búsqueda no sustituyen esa integración.


## 2026-10-26 — Integración de detección por enlace y ampliación acotada de Instagram

- PR #105 integrado en `main` mediante squash, commit `d5015db0c1a0b2082e7d7698136325c44249fdc7`: una publicación que incluya un enlace directo `jusnoticias.juschubut.gov.ar/?p=ID` puede asociarse a la nota por su ID, sin depender de que el título esté repetido en el texto.
- Se aplicó también la ampliación de PR #106 directamente sobre `main`, porque al fusionar #105 el PR encadenado dejó de ser integrable sin conflicto. Instagram pagina hasta 3 bloques de 30 publicaciones por cuenta monitoreada (máximo 90), solo cuando Meta devuelve `paging.next`; la respuesta y el tablero muestran cuántas publicaciones se consultaron.
- Se sincronizaron la plantilla y las dos vistas HTML públicas y se agregó una prueba de regresión para el límite de paginación.
- **Validación pendiente:** GitHub Actions sigue terminando con `runner_id: 0` y sin pasos ejecutados. El código no se declara probado por CI hasta que un runner ejecute la suite. La paginación sigue limitada a las cuentas cargadas y a los permisos/respuestas que conceda Meta; no equivale a búsqueda global de Instagram.


## 2026-10-26 — GitHub Actions frenado por minutos; revisión del trabajo de GPT en redes (Claude)

**Problema:** desde el 25/10 20:09 (hora argentina) ninguna tarea de GitHub Actions arranca. El aviso de GitHub es: «The job was not started because recent account payments have failed or your spending limit needs to be increased». El repositorio es privado: el plan gratuito trae 2.000 minutos por mes y en octubre se superaron (estimación facturable aproximada: ~1.400 min del relevamiento cada 2 h —131 corridas de ~11 min— más ~700 min de pruebas por los muchos cambios de estos días). Consecuencia: datos congelados en la corrida del 25/10 18:40 y verificaciones de PR sin ejecutarse (se ven «failure» en 3 segundos, sin pasos). Cloudflare Pages es independiente y sigue publicando.

**Decisión del usuario:** hacer público el repositorio para recuperar las ejecuciones (minutos gratis e ilimitados en repos públicos) y pasar el relevamiento a cada 4 horas. Antes se revisó todo el historial (1.013 commits) buscando claves y tokens: no hay secretos guardados; las claves están en los secretos de GitHub/Cloudflare. Volver a privado recién cuando se renueve el cupo mensual (ver la fecha en Billing): si se vuelve antes, se frena otra vez. Con 4 horas el relevamiento solo usa ~2.000 min/mes, en el límite; si vuelve a privado, conviene 6 horas o reducir pruebas duplicadas.

**Cambios de este PR:** cron cada 4 horas (21:59, 01:59, 05:59, 09:59, 13:59 y 17:59 hora argentina) y textos del tablero, manual y README actualizados. Arreglo de la prueba `test_seccion_compartidos_enlaza_cuenta_publicacion_y_nota`: GPT exigía el texto literal «Buscar en Instagram», pero ese texto se arma en el navegador ('Buscar en ' + red); la prueba fallaba siempre y, al volver Actions, iba a frenar el guardado de datos.

**Revisión del trabajo de GPT del 25/10 (redes):** objetivo: detectar repercusiones en redes (caso de prueba: Reel `instagram.com/reel/De3-0ZbiUYN`, no detectado). Hecho: #104 auditoría de cobertura (abierto, diagnóstico correcto), #105 vincular publicaciones con enlace `/?p=ID` a su nota (revisado, correcto), #106 Instagram hasta 90 publicaciones por cuenta (PR abierto pero los commits ya están en main), #107 analizador manual de enlaces de cualquier red (fusionado aunque su propio PR decía no integrar sin pruebas). Ninguno se verificó en CI (Actions frenado). El caso del Reel sigue sin resolverse: falta saber de qué cuenta es y sumarla a `data/cuentas_monitoreo.json`.


## 2026-10-26 — Radar de redes: comparación más estricta y búsqueda de cuentas en todas las redes (Claude)

- **Diagnóstico:** el recolector de redes (`functions/api/compartidos.js`) marcaba como «Detectada automáticamente» cualquier publicación con 3 palabras en común con un título (ej.: Reels de @elcomodorense y @lu20radio_chubut que no eran nuestra nota). Además, el radar es chico: Instagram vigila 23 cuentas, YouTube 16, Facebook 46, X 26 y TikTok 3; 71 medios del inventario no tienen redes identificadas.
- **Comparación más estricta:** además del mínimo de 3, se pide al menos el 60 % de las palabras distintivas del título. Solo el enlace directo `/?p=ID` o el título completo son «Coincidencia fuerte»; el resto figura «A verificar (N de M palabras del título en común)». Probado: «Condenan a un hombre por estafas en redes sociales» ya no se asocia a la nota de la comerciante de Madryn.
- **Búsqueda de cuentas en todas las redes:** nuevo `scripts/descubrir_redes.py` y flujo manual «Descubrir redes de los medios»: lee la portada de cada medio sin redes identificadas y lista sus cuentas de Facebook, Instagram, X, YouTube y TikTok. No guarda nada; el informe queda en el registro de la ejecución para revisarlo con el usuario antes de sumar cuentas a `data/cuentas_monitoreo.json`.
- **Qué se puede vigilar automáticamente por red:** Instagram (cuentas de empresa de la lista; próximo paso: hashtags y etiquetas a nuestra cuenta) y YouTube (búsqueda por título; próximo paso: vigilar los canales de los medios). Facebook, X y TikTok no tienen API gratuita para leer publicaciones de terceros: sus cuentas sirven para las búsquedas asistidas y para el analizador de enlaces.


## 2026-10-26 — Radar de redes ampliado: 158 cuentas nuevas (Claude)

- **Origen:** flujo «Descubrir redes de los medios» (run [40261184386](https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40261184386)) sobre los 71 medios sin redes identificadas: 50 con cuentas en su portada, 5 sin redes visibles y 16 que no se pudieron abrir (403 o sin dirección: LU17, Diario Chaco, Noticias de Bariloche, El Mediador, El Extremo Sur, Tiempo Sur, entre otros).
- **Aprobado por el usuario y cargado en `data/cuentas_monitoreo.json`:** 158 cuentas nuevas — Instagram 41, Facebook 38, X 38, YouTube 27 y TikTok 14 —, con estado «Identificada en el sitio del medio (26/10/2026); sin repercusión confirmada todavía». Se suma @cadena3com (apareció en una búsqueda del usuario con repercusión de una nota nuestra).
- **Instagram pasa de 23 a 64 cuentas vigiladas** por «Buscar ahora». Entre ellas: Patagonia (El Valle Online, Madryn Urbana, Mil Patagonias, La Opinión Austral, FM de la Cordillera, Atento Chubut, Río Negro, LM Neuquén, ANBariloche, Noticias del Bolsón), nacionales y judiciales (Diario Judicial, Revista Quórum, Clarín, A24, Perfil, Página 12, Ámbito, La Voz, El Doce, MDZ, 0223, Flipr, Cadena 3) y medios de otras provincias que ya publicaron notas nuestras.
- **Límite de Meta:** las cuentas nacionales llevan `"paginas": 1` (se revisan 30 publicaciones en vez de 90) para no agotar el límite de consultas por hora; `functions/api/compartidos.js` respeta ese campo.
- **Excluidos:** medios extranjeros sin relación (El Peruano, FPP Perú, Presidencia de República Dominicana, Acento, Caracol Radio, Diario Sur, Radio Sintonía, El Periscopio) y cuentas de publicidad encontradas en portadas (comercios). De cada medio se tomó solo la primera cuenta por red.
- **No se borraron filas:** los 39 pendientes «Por identificar» resueltos quedan con estado «Identificado el 26/10/2026».
- **Qué se usa en cada red:** Instagram, búsqueda automática; YouTube, por ahora búsqueda por título (próximo paso: vigilar los canales cargados); Facebook, X y TikTok sirven para la búsqueda asistida y el analizador de enlaces (no hay API gratuita para leer publicaciones de terceros).
- **Pendiente:** probar «Buscar ahora» en producción con las 64 cuentas y revisar si Meta devuelve errores en alguna (cuentas personales no admiten esta consulta); próximos pasos: hashtags y etiquetas a nuestra cuenta en Instagram, y canales de medios en YouTube.


## 2026-10-26 — Radar de redes, fase 2: etiquetas, hashtags, canales de YouTube y tandas (Claude)

Aprobado por el usuario. Cambios en `functions/api/compartidos.js` y en el botón «Buscar ahora» del tablero:

- **Instagram, etiquetas:** lee las publicaciones donde otras cuentas etiquetan a nuestra cuenta (`/{IG_USER_ID}/tags`), aunque esa cuenta no esté en la lista. Si el texto no permite saber la nota, entra como «A verificar (etiquetó a nuestra cuenta; falta identificar la nota)».
- **Instagram, hashtags:** busca en #justiciachubut, #poderjudicialchubut, #puertomadryn, #trelew y #comodororivadavia (Meta permite 30 hashtags distintos por semana; solo devuelve publicaciones de las últimas 24 h y no informa la cuenta). **Puede requerir un permiso de Meta que la app no tenga**: si Meta lo rechaza, el tablero lo muestra como «no disponible» con el motivo.
- **YouTube, canales de medios:** lee los últimos 25 videos de cada canal de la lista (43 canales) y los compara con todas las notas. Formatos `/channel/UC…`, `/user/…` y `@…`; los `/c/…` se prueban como @usuario y, si YouTube no los encuentra, figuran como error de ese canal.
- **Tandas (posible causa de que el recolector diera pocos resultados):** Cloudflare limita las consultas externas por pedido (50 en el plan gratuito). Con 64 cuentas de Instagram más los canales se superaba. Ahora el tablero pide primero un plan (`/api/compartidos?plan=1`) y después cada tanda por separado (`?fuente=…&lote=…`): 12 cuentas de Instagram (máx. 36 consultas) o 20 canales (40) por pedido. Probado con respuestas simuladas: ninguna tanda supera 40 consultas y el tablero junta los resultados y muestra el resumen por fuente.
- Se corrigió además que «publicaciones consultadas» de Instagram nunca llegaba al tablero (la API no lo devolvía).
- **Falta:** probar «Buscar ahora» en producción y anotar qué responde Meta para etiquetas y hashtags.


## 2026-10-26 — Primera prueba real del radar ampliado (resultado informado por el usuario) (Claude)

Resultado de «Buscar ahora» en producción:
- **Instagram (cuentas):** 64 cuentas, 842 publicaciones consultadas, **35 cuentas con error**. 5 publicaciones detectadas, todas «A verificar» (@lu20radio_chubut ×2, @radio3_cadenapatagonia, @metadatanoticias, @eqsnotas).
- **Instagram (etiquetas):** Meta respondió «(#10) Application does not have permission for this action». Falta un permiso en el token de Meta (probablemente `instagram_manage_comments`, que pide la lectura de etiquetas). Se arregla regenerando el token con ese permiso; queda activa y lo informa mientras tanto.
- **Instagram (hashtags):** Meta exige aprobar «Instagram Public Content Access» (revisión de la app). **Se apaga** hasta tener la aprobación (se reactiva con la variable `IG_HASHTAGS=1` en Cloudflare) y se informa en «Búsqueda no automática».
- **YouTube (canales de medios):** 39 canales revisados, 4 con error (probablemente direcciones `/c/…` que no se resolvieron como @usuario). Sin videos coincidentes en el período.
- **Tandas:** funcionaron (ninguna fuente cayó por el límite de Cloudflare).

Cambio: el tablero ahora muestra, debajo del resumen, un desplegable «Ver qué cuentas o canales dieron error y por qué», agrupado por motivo, para corregir la lista (cuentas personales que Meta no permite consultar, nombres de usuario mal escritos, canales no encontrados).


## 2026-10-26 — Instagram: error en las 64 cuentas en la segunda búsqueda seguida (Claude)

- La segunda vez que se tocó «Buscar ahora» (pocos minutos después de la primera) Instagram dio **error en las 64 cuentas y 0 publicaciones**. La primera vez habían fallado 35. Causa más probable: **límite de consultas por hora de Meta** (cada búsqueda hacía hasta ~150 consultas con 3 páginas por cuenta); las 35 de la primera vez pueden ser en parte el mismo límite al final de la búsqueda y en parte cuentas personales o mal escritas. Falta confirmar con el detalle de errores.
- Cambio: por defecto se lee **1 página (30 publicaciones) por cuenta** en vez de 3, así cada búsqueda hace ~64 consultas. Las cuentas pueden pedir más con `"paginas"`.
- Recomendación de uso: **no tocar «Buscar ahora» más de una vez por hora**; si da error en todas las cuentas, esperar una hora.


## 2026-10-26 — Documentación del tablero (Claude)

- A pedido del usuario se armaron dos documentos y se guardaron en PDF en `documentos/`:
  - `Tablero_JusNoticias_como_funciona.pdf`: explicación simple (para qué sirve, fuentes, estados, secciones, acciones, actualización, límites y glosario).
  - `Tablero_JusNoticias_arquitectura_tecnica.pdf`: diagrama general, estructura del repositorio, relevamiento paso a paso, archivos de datos, flujos de Actions, protecciones del historial, generación del tablero, funciones de Cloudflare y bases D1/KV, nombres de secretos (sin valores), pruebas, costos y límites, forma de trabajo y pendientes.
- Las versiones editables están como documentos de Claude; si cambian, hay que volver a exportar los PDF.


## 2026-10-26 — Corregir enlaces de redes que derivaban a Google

- **Problema:** en «Quién compartió nuestras notas», si no había una URL directa a la nota del medio, el tablero armaba una búsqueda de Google. Eso no era el enlace a la cuenta del medio y podía confundirse con la publicación original.
- **Cambio en la rama `arreglar/enlaces-redes-cuentas`:** la columna pasa a llamarse «Nota o cuenta del medio». Si existe un enlace directo a la nota, abre esa nota; si no, abre el perfil de la cuenta cuando está identificado en el inventario; si tampoco hay perfil fiable, muestra que la nota está pendiente de localizar y no inventa una URL de Google.
- **Búsqueda asistida de Instagram:** el enlace deja de abrir Google y pasa al buscador de palabras clave dentro de Instagram. La búsqueda puede requerir iniciar sesión y no garantiza encontrar todas las publicaciones.
- **Pruebas:** se actualizaron las comprobaciones para exigir el enlace de perfil cuando existe, impedir que esa columna use Google como sustituto y verificar la ruta de búsqueda de Instagram. La salida pública debe regenerarse con `scripts/armar_publico.py` al integrar el cambio.
- **Límites:** no se inventan usuarios ni se presenta un perfil como si fuera la URL exacta de un post. Las publicaciones sin enlace directo siguen marcadas como pendientes de verificar.


## 2026-10-26 — Evitar que la API de revisiones deje muerto el tablero

- **Problema corregido:** la inicialización esperaba la respuesta de `/api/revisiones` antes de dibujar la portada y el tablero. Si esa petición quedaba pendiente, los indicadores seguían en `—` y el botón de entrada no se activaba.
- **Cambio:** la consulta ahora se cancela a los 3,5 segundos; si el historial no responde, el tablero continúa con los datos publicados y deja el aviso de que se omitió el historial de revisiones. La consulta normal sigue funcionando cuando la API responde a tiempo.
- **Archivos sincronizados:** `templates/tablero.html`, `publico/index.html` y `publico/tablero_publico.html`.
- **Prueba de regresión:** se agregó una prueba que verifica el límite de espera y la limpieza del temporizador.
- **Límite:** esta protección evita que una API lenta congele toda la interfaz; no sustituye la reparación de la API si sigue fallando.


## 2026-10-26 — Búsqueda pública gratuita de Facebook

- Se agregó la fuente automática **Facebook (búsqueda pública)** en `functions/api/compartidos.js`. Consulta el RSS público de Bing con el título de hasta diez notas recientes y busca resultados indexados en `facebook.com`; trabaja en dos tandas de cinco consultas para limitar la carga.
- Solo acepta enlaces que parecen apuntar a una publicación directa de Facebook y cuya fecha y texto se relacionan con la nota dentro de la ventana prevista. Los resultados se deduplican con los de otras fuentes y conservan URL directa, fecha, cuenta/página y motivo de coincidencia.
- No requiere suscripciones, tokens ni una API paga. No reemplaza el acceso de Meta: encuentra únicamente publicaciones públicas indexadas por Bing, por lo que no cubre todo Facebook. Si el buscador bloquea la consulta o no devuelve RSS utilizable, el error se informa por nota; la ausencia de resultados no demuestra que no existan publicaciones.
- Se agregó una prueba estática de regresión. La validación de funcionamiento real requiere ejecutar la búsqueda en Cloudflare, porque la respuesta del buscador depende del acceso externo y de lo que tenga indexado.


## 2026-10-26 — Incidente de inicialización: tabla de publicaciones compartidas

- **Síntoma informado:** indicadores sin valor y botón de entrada al tablero sin respuesta. La traza del navegador termina en enlaceNotaSitioMedio → celdaNotaSitioMedio → dibujarCompartidos; no se recibió el texto inicial del error, por lo que no se atribuye a una propiedad concreta sin evidencia.
- **Causa probable identificada por historial y orden de ejecución:** el bloque de «Quién compartió nuestras notas en redes» se incorporó en el commit [9eb0c573](https://github.com/ACJ2026/redes-jusnoticias/commit/9eb0c5736a729c91e3eec2aced30015533fa2be5) y se ejecutaba sin aislamiento durante la inicialización. Una excepción en esa tabla podía detener el resto del script antes de registrar los manejadores de botones y ejecutar draw(). La posterior mejora de enlaces directos ([6bb9cfcc](https://github.com/ACJ2026/redes-jusnoticias/commit/6bb9cfcc4a972a44dd6520826c2ec0e8d20cc3b2)) amplió la lógica de resolución de enlaces de la misma sección. No hay evidencia suficiente para afirmar cuál expresión exacta arrojó la excepción original.
- **Cambios correctivos:** normalización de arreglos y filas, validación de objetos antes de leer propiedades, validación de URL como texto, manejo de errores por fila y captura global alrededor del render de compartidos. Si la sección secundaria falla, muestra un aviso y deja continuar el resto del tablero.
- **Regresión agregada:** prueba estática que exige las guardas y la captura de errores para esta sección.
- **Relación con los cambios recientes:** los commits [beed4d44](https://github.com/ACJ2026/redes-jusnoticias/commit/beed4d44e312b5b3e7c53566e29b4715c05f995f) y [099a0cf4](https://github.com/ACJ2026/redes-jusnoticias/commit/099a0cf4d85ff0b78d4f34b31372ac064e0a3fd0) desacoplaron la carga de revisiones para que una API lenta no bloqueara el tablero; no modificaron la lógica de enlaces de compartidos. La reconstrucción de HTML en [c17d2045](https://github.com/ACJ2026/redes-jusnoticias/commit/c17d2045488ed7643cad0d63950c0117d5826505) sincronizó los HTML públicos con la plantilla, pero no aislaba las excepciones de la tabla.
- **Verificación de CI:** correcta en [validación 40354366353](https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40354366353) y [reconstrucción 40354366399](https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40354366399). Ambos HTML públicos fueron reconstruidos y se comprobó que contienen las guardas nuevas.
- **Cloudflare Pages:** despliegue de producción [df7e23dd](https://github.com/ACJ2026/redes-jusnoticias/commit/df7e23dd53184ea004a3a2a621d97b46209747f7) finalizó con estado success y figura como latest/canonical deployment: https://d86510d1.jusnoticias.pages.dev.
- **Límite:** no se pudo hacer una prueba interactiva real de navegador desde esta sesión ni recuperar el texto inicial de la excepción original. El área afectada está aislada para que un fallo de esta tabla no detenga el resto del tablero; el diagnóstico de la expresión original exacta sigue siendo probable, no confirmado.


## 2026-10-26 — Enlaces sociales no verificados presentados como directos

- **Causa encontrada:** la API de `functions/api/compartidos.js` ya distinguía `verificacion: "fuerte"` de `verificacion: "a_verificar"`, pero `templates/tablero.html` ignoraba esa marca y mostraba «Ver publicación directa» ante cualquier URL HTTP. Los registros históricos sin estado de verificación también se trataban como enlaces directos. El formato de URL no demuestra que el contenido corresponda a la nota.
- **Corrección:** solo las coincidencias fuertes conservan un enlace social clicable. Las candidatas débiles se muestran como «Candidata sin confirmar; enlace oculto» y los registros históricos sin verificación como «Enlace registrado sin verificar». El resumen separa coincidencias fuertes de candidatas.
- **Prueba de regresión:** `tests/test_tablero_publico.py` ahora exige que el renderizador oculte los enlaces no verificados.
- **Documento del incidente:** [docs/INCIDENTE_ENLACES_COMPARTIDOS.md](docs/INCIDENTE_ENLACES_COMPARTIDOS.md), con la relación de los cambios anteriores y los pasos de cierre.
- **Commits correctivos:** plantilla [c9d8de8c](https://github.com/ACJ2026/redes-jusnoticias/commit/c9d8de8c121a5651984caf73accbbe0c493ea1e7), prueba [ff70d7ff](https://github.com/ACJ2026/redes-jusnoticias/commit/ff70d7ffb1bf39b2feed6edbf36dda09bf1a6649) y documentación [88f86cdd](https://github.com/ACJ2026/redes-jusnoticias/commit/88f86cdd034e907f806a7012d29e155e86999bd4).
- **Validación de CI:** correcta en [workflow 40407791620](https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40407791620); reconstrucción de HTML correcta en [workflow 40407763304](https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40407763304). Ambos HTML públicos contienen la lógica nueva.
- **Despliegue:** Cloudflare informa como despliegue canónico exitoso el commit `9abb60da689c546b7f9b8c71b23d395d04132395`, publicado en `https://jusnoticias.pages.dev/`.
- **Límite de verificación:** el entorno de esta sesión no pudo acceder por HTTP al sitio para una prueba interactiva; no se afirma que se hayan probado visualmente los enlaces en navegador. El comportamiento automático ya impide abrir como directas las candidatas débiles o las URLs históricas sin verificación.


### 2026-10-27 — Consistencia de estados y vigencia visible

- Incidencia: la nota 14884 («Puerto Madryn: condenan a una comerciante por difamar a una vecina en redes sociales») mostraba 24 medios, pero 19 confirmados y 5 pendientes, aunque el relevamiento manual aportado incluía enlaces directos verificados para los 24.
- Datos: se actualizaron los 24 registros de medios de esa nota con los enlaces directos y la verificación manual indicados en la revisión. No se eliminaron registros históricos.
- Criterio: un resultado de buscador o una URL por sí solos no prueban que la publicación esté verificada. El tablero ahora exige un método explícito de revisión (revisión completa, verificación manual, revisión de texto o verificación automática documentada), además de URL directa y ausencia de estado pendiente/Google Noticias.
- Vigencia: el pie del tablero advierte cuando la fecha del relevamiento supera las 24 horas o falta/no se puede interpretar la fecha. Se distingue la fecha del relevamiento de las consultas en vivo de redes y Google.
- Regresión: se añadieron pruebas estáticas para evitar que «Buscador web» se trate como verificación y para comprobar el aviso de datos vencidos.
- Automatización: el workflow `.github/workflows/reconstruir-publico.yml` ya contempla cambios en plantilla, datos y pruebas; al integrar esta rama debe regenerar ambos HTML públicos y ejecutar `node --check` y la suite de unittest.
- Validación final: suite de regresión y validación del tablero correctas en GitHub Actions `40507446150` y `40507548209`; ambos HTML públicos sincronizados en `40507547948`. Cloudflare Pages confirmó despliegue de producción exitoso del commit `a30d206913741dd5babd3502242dd3b15e05d343`. El tablero público quedó actualizado; no se realizó una prueba visual interactiva por navegador.


### 2026-10-27 — Falsas coincidencias temáticas en la nota 14664

- Incidencia reportada: «El Poder Judicial de Chubut participa del IV Congreso Nacional Penal Adolescente y Juvenil» mostraba 7 medios, 2 confirmados y 5 pendientes. Varios enlaces eran fichas de Google Noticias o artículos sobre otras delegaciones/capacitaciones del mismo tema; no probaban que esos medios hubieran publicado esta nota.
- Causa raíz: `scripts/actualizar.py` comparaba cada texto con la mejor nota en la ventana temporal y aceptaba cualquier similitud de frases de al menos 20% como confirmación. Si no alcanzaba ese valor, una coincidencia de términos podía crear un pendiente. No se exigía evidencia de que el artículo fuera la misma publicación y no solo una cobertura del mismo congreso.
- Corrección preventiva: se añadió `scripts/relevancia_publicaciones.py`, un criterio común y conservador que exige evidencia sustancial de reproducción en el cuerpo y una coincidencia específica del título o similitud de frases muy alta. `scripts/actualizar.py` y `scripts/verificar_publicaciones.py` usan ahora el mismo criterio antes de asociar una URL a una nota. Los registros sin evidencia suficiente se excluyen del conteo y se conserva el historial.
- Datos de la nota 14664: solo Noticias PMY conserva estado confirmado porque el enlace reproduce el título y contenido de la nota. CHACODIAPORDIA.COM, Diario La Portada, Metadata Noticias, Del Mar Digital, Canal Doce Misiones, La Nota San Juan y las cinco referencias de Google Noticias quedaron fuera del conteo con un motivo explícito. En los casos de Google Noticias no se afirma que el medio nunca publicara algo: se indica que la referencia no acredita una publicación directa de esta nota.
- Regresión: se agregaron pruebas para que una copia real se acepte, una noticia distinta sobre el mismo congreso se rechace, ambos recolectores utilicen el criterio compartido y la nota 14664 cuente únicamente Noticias PMY.
- Documentación complementaria: `docs/REVISION_FALSAS_COINCIDENCIAS_NOTA_14664_2026-10-27.md`.
- Estado al registrar: cambios preparados en la rama `fix/relevancia-publicaciones-nota-14664-2026-10-27`. Pendiente validar con GitHub Actions, reconstruir los HTML públicos y comprobar el despliegue antes de considerar resuelta la incidencia en producción.

### 2026-10-27 — Corrección de regresiones recurrentes del relevamiento automático

- Incidente: la corrida 40514132535 generó archivos temporales, pero no guardó ni publicó porque dos regresiones fallaron. En la nota 14664 reaparecieron coberturas del mismo congreso como si fueran la publicación de JusNoticias; en la nota 14884 cinco medios quedaron fuera del conjunto que la prueba consideraba verificado.
- Causa confirmada en los logs: la exclusión de la nota 14664 solo estaba representada en el historial existente y podía reaparecer por nuevas búsquedas. En la nota 14884, las URLs manuales se condicionaban a que la nota viniera en el feed actual, antes de recuperar notas históricas; por eso podían no reingresar. Un registro de Perfil on MSN está explícitamente clasificado como otra noticia y debe permanecer excluido, conservando los 24 medios verificados restantes.
- Corrección en la rama fix/relevamiento-estable-2026-10-27:
  - scripts/actualizar.py vuelve a aplicar las URLs manuales de Radio Chubut, Canal 12, Cholila Online y ADN Sur al final del procesamiento, después de filtros y deduplicación; así no dependen del feed actual ni de la clasificación automática previa.
  - scripts/actualizar.py y scripts/verificar_publicaciones.py aplican una lista explícita de coberturas del congreso que no acreditan la misma nota. Una decisión manual posterior de confirmar sigue teniendo prioridad.
  - tests/test_tablero_publico.py comprueba que esas cuatro URLs quedan verificadas, que Perfil on MSN permanece excluido sin reducir los 24 medios verificados y que los medios bloqueados no vuelven al conteo.
- Protección de datos: no se editan los JSON históricos ni se elimina ninguna fila. Las decisiones automáticas solo cambian el estado de las filas excluidas; el historial sigue conservado para auditoría.
- Validación de CI: las tres comprobaciones pasaron en el commit 29d44c95c173a69343aad94637627a226302d69b: regresiones del historial (run 40522775550), verificador de publicaciones (run 40522775897) y validación del tablero/fuentes (run 40522775552).
- Estado actual: PR 125 abierta, pendiente de integración. La suite no ejecutó el relevamiento completo ni confirmó una publicación de producción; no dar por actualizado el tablero hasta integrar y verificar una corrida real.

- Refuerzo posterior a la integración: la exclusión de la nota 14664 normaliza mayúsculas y espacios en el nombre del medio, tanto en el recolector como en el verificador. Esto evita que una variante de capitalización haga reaparecer una cobertura temática. Se agregó una regresión específica para esa condición.


### 2026-10-27 — Validación de medios y nuevo intento de relevamiento completo

- Se detectó una regresión en la prueba de `tests/test_tablero_publico.py`: esperaba 21 medios, aunque el conjunto vigente de `data/rep2.json` contiene 24 medios elegibles para la nota 14884, excluyendo Perfil on MSN. Se restauró la expectativa correcta de 24; no se usó la prueba para alterar ni reducir el historial.
- Validación posterior: los workflows de validación y reconstrucción pública finalizaron correctamente: [validación 40529633846](https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40529633846) y [reconstrucción 40529633936](https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40529633936).
- Se solicitó un nuevo relevamiento completo con el commit `b3fb14f764e48e604221457c3a8c1c40c7a7ef75` (run [40526068741](https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40526068741)). En la última revisión, esa ejecución seguía activa en «Revisar medios y Google Noticias»; no se confirmó que hubiera guardado los datos nuevos.
- Se cambió la concurrencia del workflow `.github/workflows/actualizar.yml` a `cancel-in-progress: true` para permitir que una ejecución nueva reemplace una anterior de la misma concurrencia. El cambio quedó en el commit `795ee67af03da3fb6f58529fedb17dc4c82e7e58`; el nuevo run [40529795882](https://github.com/ACJ2026/redes-jusnoticias/actions/runs/40529795882) estaba en cola al momento de registrar esta entrada.
- **Estado de actualización:** pendiente. No afirmar que el tablero o `data/actualizado.txt` se renovaron hasta que el relevamiento termine correctamente y se compruebe la fecha guardada y la salida pública.
- **Siguiente paso:** seguir los runs 40526068741 y 40529795882; si uno finaliza correctamente, comprobar `data/actualizado.txt` y la salida pública. Si falla, registrar el error real del log antes de corregir.


## 2026-10-27 — Estabilizar el relevamiento: decisiones como datos, pruebas por mecanismo y corridas sin cancelar (Claude)

**Situación:** el tablero no guardaba datos desde el 27/10 06:45 (hora argentina). Desde los cambios del #122 todas las corridas fallaron o se cancelaron (1 falla por prueba, 1 por regresiones y 4 canceladas por empujes seguidos a `main`).

**Causas:**
1. Correcciones por nota cargadas como listas fijas en el código (`FUENTES_VERIFICADAS` para la nota 14884 en dos lugares de `actualizar.py`; `MEDIOS_NO_VERIFICADOS_14664` en `actualizar.py` y `verificar_publicaciones.py`).
2. Pruebas que exigían números de los datos vivos («la 14884 tiene 24 medios», «la 14664 solo Noticias PMY»): corren antes de guardar y frenan el guardado si una corrida cambia esos datos. Se llegó a cambiar el número esperado de 24 a 21 y de nuevo a 24.
3. `cancel-in-progress: true` en `actualizar.yml`: cada empuje al recolector cancelaba la corrida en curso.
4. **Error en el conteo:** la lista `metodoVerificado` del tablero no incluía las confirmaciones manuales («Confirmada manualmente»), así que las publicaciones confirmadas con el botón **Confirmar** dejaban de contarse como verificadas.

**Cambios:**
- Las 8 URLs verificadas de la nota 14884 (confirmar) y las 11 URLs de la nota 14664 (descartar) pasan a `data/revision_manual.json`, el mecanismo general que ya existía (`aplicar_revision_manual`). Se borraron las listas fijas del código; el verificador ahora respeta cualquier decisión manual (confirmar o descartar) sin reabrirla.
- El tablero cuenta como verificada toda publicación con confirmación manual y enlace directo.
- `cancel-in-progress: false`: una corrida nueva espera a la anterior.
- Pruebas: se reemplazaron las que exigían números por pruebas del mecanismo (las decisiones viven en `revision_manual.json`, al aplicarlas la 14664 no cuenta los medios descartados, una confirmación manual cuenta en el tablero, el flujo no cancela corridas). Se conservan las pruebas de GPT sobre el criterio de «misma nota» (`relevancia_publicaciones.py`).
- No se tocaron `data/rep2.json` ni otros datos históricos.

**Para revisar con el usuario (cambio de conteo de GPT no consultado):** desde el #120 el tablero ya no cuenta como verificadas las filas con método «Buscador (solo sep–oct)» (42) ni «Buscador web» (7). Puede ser correcto, pero cambia las cifras.

**Reglas de trabajo para todas las IAs (Claude y GPT):**
1. Nada directo en `main`: siempre rama + PR, y fusionar solo con los chequeos en verde.
2. Una corrección de una nota puntual (confirmar o descartar una publicación) se carga en `data/revision_manual.json` o con los botones del tablero, nunca como código.
3. Las pruebas verifican mecanismos, no cantidades de los datos vivos.
4. Antes de cambiar cómo se cuenta o se detecta, consultar al usuario.
5. No cambiar la concurrencia del flujo de actualización ni lanzar corridas en cadena.
6. Revisar los PR abiertos y los últimos cambios antes de empezar, y anotar todo en esta bitácora.


## 2026-10-27 — Reglas para las IAs (Claude)

- Nuevo `docs/REGLAS_IA.md` (y `AGENTS.md`/`CLAUDE.md` en la raíz, que Codex y Claude leen solos): reglas de trabajo para Claude y GPT/Codex y tabla de los errores del 24 al 27/10/2026 con su corrección. `REGLAS.md` ahora remite a ese archivo. A pedido del usuario, para que GPT lo lea antes de empezar.


## 2026-10-27 — Nota 14925 (Plan Óvalo y Ford, Esquel): comparación con Google (Claude)

- La actualización de las 12:35 falló por la prueba vieja de «24 medios en la 14884» (arrancó con el código anterior al #126). La siguiente (13:09) anduvo bien y guardó datos.
- Comparación pedida por Ignacio: Google mostraba 10 medios y el tablero 6 (3 de ellos solo con enlace de Google Noticias, «a verificar»).
- Se cargaron en `data/revision_manual.json` 8 confirmaciones con enlace directo: ADN Sur, El Patagónico, EQS Notas, El Monterizo, Chubutline, El Chubut, Red43 y La Posta Comodorense. Los sitios no se pudieron abrir desde el entorno de Claude; se confirmaron por título, medio y fecha del buscador. Examedia (copia de El Chubut) queda sin cargar hasta que Ignacio decida si los agregadores cuentan.
- **Por qué se escaparon (simulando el filtro `gmatch` con los títulos reales):**
  - ADN Sur y El Patagónico usan títulos distintos al de JusNoticias («Compró un auto por plan de ahorro…», «Sancionan en Chubut a Plan Óvalo y Ford»): comparten menos de 2 palabras clave con el título oficial y el filtro los rechaza sin leer el texto.
  - EQS Notas y El Monterizo sí pasan el filtro: lo más probable es que Google todavía no los tuviera indexados a la hora de la corrida.
  - Chubutline, El Chubut y Red43 quedaron solo con el enlace de Google Noticias porque el verificador no logró resolver la redirección al enlace real.
- **Propuesta para que no vuelva a pasar (pendiente del OK de Ignacio, porque cambia la detección):** segunda oportunidad por texto para resultados rechazados por título, y búsqueda del enlace real en el sitio del medio cuando solo hay enlace de Google Noticias.


## 2026-10-27 — Que el tablero traiga al menos lo mismo que Google (Claude)

**Objetivo de Ignacio:** si el tablero no trae al menos lo mismo que Google, no sirve.

**Diagnóstico en GitHub (rama `claude/diagnostico-buscador`, solo lectura, nota 14925):**
- Desde GitHub, Google Noticias devuelve casi nada: 0 o 1 resultado por búsqueda (solo JusNoticias y El Chubut). Bing Noticias trajo El Diario Web, El Chubut, ADN Sur y El Patagónico, con enlace directo.
- Las 9 páginas de los medios se pudieron leer. 5 copian el comunicado (el criterio de «misma nota» las confirma); 4 lo cuentan con palabras propias (ADN Sur, EQS Notas, El Monterizo, La Posta) y el verificador las sacaba del conteo.
- Control contra las demás notas de esos días: con la nota correcta, ≥33 % del texto del medio y ≥3 términos del título; con cualquier otra, ≤16 % y ningún término del título.

**Decisión de Ignacio (opción A):** el mismo caso contado con palabras propias del medio cuenta como verificado.

**Cambios:**
- `relevancia_publicaciones.py`: nuevo criterio «mismo caso» (≥2 términos del título, ≥40 términos del cuerpo y ≥25 % del texto del medio) y `es_misma_publicacion()`, que usan el recolector y el verificador.
- `actualizar.py`: más consultas a Bing para notas recientes; los enlaces directos tienen prioridad sobre los de Google Noticias; segunda oportunidad por texto para resultados del buscador cuyo título no alcanza (se lee la página y se asigna solo si la nota correcta es la de más evidencia); una redacción propia ya no queda con confianza baja. Los artículos leídos con el criterio anterior se releen una vez.
- `verificar_publicaciones.py`: acepta «mismo caso» y lo explica en el motivo.
- Nueva prueba en seco (`prueba-relevamiento.yml`): en cada PR que cambie la detección corre el relevamiento completo sin guardar y muestra qué medios nuevos aparecen.
- `scripts/diagnostico_buscador.py`: herramienta de diagnóstico para comparar una nota con los buscadores.

**Pendiente:** lectura directa de las últimas noticias de cada medio conocido (sin buscadores) y control diario de «aparece en buscadores y no en el tablero».


## 2026-10-27 — Nota 14925 igualada a Google y dos reglas nuevas (Claude)

- **Reglas de Ignacio:** (1) toda difusión de una nota de JusNoticias cuenta, también la copia de otro medio (Examedia); (2) las mejoras son hacia adelante: no se completan notas anteriores. Agregadas a `docs/REGLAS_IA.md`, `AGENTS.md` y `CLAUDE.md`.
- **Nota 14925 (Plan Óvalo):** nueva búsqueda web; se confirmaron en `data/revision_manual.json` Examedia, Canal 12 (estaba con confianza baja), Radio 3 Cadena Patagonia y Canal 4 Esquel. Queda con 15 medios, todos los que muestra la búsqueda.
- Panigadi (14913): se confirmaron Examedia y El Monterizo, que faltaban respecto de Google.
- Se dejó en pausa, sin fusionar, la lectura directa de medios sin WordPress (RSS o mapa del sitio), a pedido de Ignacio.


## 2026-10-27 — Lectura directa de medios sin WordPress (Claude, aprobado por Ignacio)

- **Por qué:** con el #129 el tablero encuentra más solo, pero los medios que no usan WordPress (El Chubut, Red43, El Patagónico, El Monterizo, Examedia, Canal 4 Esquel) dependen de Google Noticias y Bing, que desde un programa traen poco. En la nota de Panigadi faltaban dos de ellos respecto de Google.
- **Cambio:** se leen directo desde su RSS o su mapa del sitio, junto con Diario Jornada y los medios descubiertos que no usan WordPress. Solo notas de los últimos 10 días (hacia adelante, regla 10) y con un tope de 600 páginas leídas por corrida. Un sitio que falla no frena la actualización.
- **Comprobación prevista:** prueba en seco del PR y, después, comparar las próximas notas nuevas con Google.


## 2026-10-27 — Lectura directa: usar las listas de noticias correctas (Claude)

- **Resultado del #131 (prueba en seco):** se leyeron 23 de 42 medios sin WordPress. Sumó solo Canal 4 Esquel y Chubut Hoy a la 14925. El Chubut, Red43 y Diario Jornada quedaron «sin lista legible».
- **Diagnóstico:** El Chubut, Red43 y El Monterizo sí publican la nota del Plan Óvalo en su mapa de noticias (`sitemap-news.xml`, `sitemaps_news.xml`). El sistema tomaba la primera lista que respondía aunque no trajera notas recientes: el RSS de Red43 es de 2025, el primer mapa de El Chubut no es el de noticias y el RSS de El Monterizo cubre unos 40 minutos. Diario Jornada no tiene lista legible. La lista de Examedia cubre pocas horas.
- **Cambio:** solo se aceptan listas con notas de los últimos días, primero los mapas de noticias, y se junta el RSS con el mapa del sitio. Se quita el nombre del medio al final del título del RSS (por ejemplo, «… - Últimas Noticias: El Chubut»).
- **Prueba en seco del #132:** se leyeron 30 de 42 medios sin WordPress. A la 14925 se sumaron solos Chubut Hoy, Canal 4 Esquel y Crónica Digital. Hubo dos coincidencias falsas por título (Red43 «Día de la Astronomía» con la 14648 e Info del Estero «Octubre Rosa» con la 14870). Por eso, en estos medios lo que coincide por título también se confirma leyendo el texto.


## 2026-10-28 — Panel en vivo en la portada (Claude, PR sin fusionar)

- **Pedido de Ignacio:** panel «en vivo» estilo Examedia, integrado a la portada (azul petróleo, títulos serif), sin datos inventados y sin mostrar un faltante como 0.
- **Servidor:** nueva `functions/api/panel-vivo.js`. Reutiliza `redes.js` (los tokens quedan en el servidor), consulta Facebook (JusNoticias y STJ), Instagram, YouTube y TikTok de los últimos 7 días. X no se consulta (su API pide créditos). Lo consultado no se escribe en `data/redes2.json` ni en `data/canales.json`: va a una caché compartida de 5 minutos (`PANEL_KV` si está vinculado, si no la Cache API). Si una red falla: «sin dato en vivo · último dato: fecha».
- `redes.js`: cada publicación trae también un `resumen` de hasta 280 letras, para poder asociarla con una nota.
- **Portada:** `publico/panel-vivo.js` y `publico/panel-vivo.css` (se cargan desde el script del tablero, así el HTML sigue teniendo un solo script). Recorrido animado de la última nota (Nota → Medios que la publicaron → Fuera de Chubut → Redes en vivo), lista de repercusiones en medios, contadores de redes en vivo con «consultado HH:MM», alcance de Instagram como dato de la cuenta (28 días), medios con más notas en 7 días, volumen de 14 días y verificadas / a verificar. «Interacción alta/media/baja» es solo ayuda visual. En celular (≤ 480 px): una sola tarjeta de etapa con puntitos y deslizable, lista de 4 filas, bloques laterales deslizables. Respeta «menos movimiento».
- **Pendiente para Ignacio:** vincular un KV propio llamado `PANEL_KV` en Cloudflare Pages (Producción y Preview) para asegurar la caché compartida.
- **Nota:** al probar se vio un error previo en la consola (`enlaceCuenta is not defined` en la sección de compartidos), ajeno a este cambio.


## 2026-10-28 — Panel en vivo fusionado y arreglo de un error de consola (Claude)

- **Panel en vivo:** PR #133 fusionado a pedido de Ignacio («dale, terminá todo»). Prueba en la vista previa con datos reales (28/10 09:36): responden Facebook JusNoticias (3.774 seguidores), Facebook STJ (10.468), Instagram (2.617; alcance de la cuenta 2,2 mil en 28 días) y YouTube (1.200). TikTok falla con «Token refresh failed» (hay que volver a autorizar desde `/api/tiktok/auth`) y X no se consulta. La caché compartida funcionó (segunda consulta desde la caché). Ninguna cuenta tuvo publicaciones en los últimos 7 días. Capturas en el PR #133 y guía en `docs/PANEL_EN_VIVO.md`. Pendiente: vincular `PANEL_KV` en Cloudflare.
- **Error de consola:** «enlaceCuenta is not defined» en la sección de cuentas que compartieron notas. `enlaceNotaSitioMedio` usaba una función definida dentro de otra; ahora resuelve el perfil con una función local con el mismo criterio. Se actualizó la prueba que exigía el texto con el error.
- **Siguiente:** reordenamiento del tablero completo con el esquema de Plausible (rama y PR aparte, sin fusionar), con el panel en vivo arriba de los números.
## 2026-10-28 — Tablero completo con el esquema de Plausible (Claude, PR sin fusionar)

- **Pedido de Ignacio:** reordenar el tablero completo como plausible.io, sin cambiar cómo se calcula ninguna cifra.
- **Barra superior fija:** título, «● en vivo · consultado HH:MM» (aviso que manda el panel en vivo), períodos en chips (Este mes, Mes pasado, 3 meses, Todo, Personalizado con los desplegables de siempre) y botones Filtro, Infografía y «?».
- **Menú de 4 secciones:** Resumen, Medios (incluye la tabla de Notas), Redes y Visitas. Los enlaces viejos siguen funcionando (#notas va a Medios, #visitas a Visitas y #guia abre la guía). La guía completa y los «Cómo leer» de cada sección pasan al panel lateral «?». Se sacó el botón duplicado «Ver el tablero completo».
- **Resumen nuevo** (`publico/tablero-plausible.js` y `.css`):
  - Panel en vivo arriba de los números.
  - 6 tarjetas: Notas publicadas, % con repercusión, Publicaciones en medios, Medios distintos, Interacciones en redes y Visitas al sitio. Sin filtro, las cuatro de medios salen de `calc()`.
  - Variación contra el período anterior de la misma cantidad de días, solo si los dos tienen dato.
  - Gráfico por día de la tarjeta elegida. Visitas no tiene serie diaria en la fuente y lo dice.
  - Tarjetas con pestañas, top 9 y «ver todo» con buscador: Medios/Ciudades/Regiones, Notas/Temas, Redes (6 cuentas con su estado) y Visitas/Buscadores.
  - Clic en una fila filtra el Resumen y aparece un chip con ✕. Por ahora el filtro no se aplica a Medios, Redes ni Visitas, y el chip lo aclara.
  - «Por verificar» deja de ser fila de Ciudades o Regiones y pasa a un aviso único con «revisar».
- **Arreglo de la entrada desde la portada:** al tocar «Ingresar al tablero completo» la pantalla va arriba de todo y el foco al título. «Atrás» del navegador vuelve a la portada en la misma posición. Cambiar de pestaña también lleva arriba.
- El resumen anterior queda en la página, oculto, porque lo usa el generador de infografías.

## 2026-10-28 — Arreglos tras la revisión con Claude en Chrome (Claude)

- **#135 fusionado por Ignacio.** Claude en Chrome revisó la versión publicada; en el mismo pedido hizo lo siguiente:
  - Creó el espacio KV `panel-vivo` en Cloudflare y lo vinculó como `PANEL_KV` en Producción y en Vista previa. Empieza a funcionar con la próxima publicación del sitio.
  - TikTok **no** necesita volver a autorizarse: `/api/panel-vivo` responde bien (ok: true). Tiene 0 publicaciones en 7 días porque el último video es del 14/10.
- **Panel en vivo, redes que responden pero no publicaron** (pedido de Ignacio):
  - El chip gris queda solo para redes con error (ok: false, como X).
  - En «Redes en vivo» se muestran los seguidores, «sin publicaciones en 7 días» y «último video: dd/mm» (o «última publicación»). La fecha sale de lo consultado (28 días) y no se suma a la semana; la ventana de 7 días no cambia.
  - Clave de caché nueva `panel-vivo:v2`, para no servir respuestas viejas sin ese dato.
- **Tablero completo:**
  - «Atrás» vuelve a dejar el botón «Ingresar» en el mismo lugar de la pantalla aunque cambie el alto de la portada. La página restaura la posición sola (`scrollRestoration = 'manual'`) y repite el ajuste unos instantes.
  - Un enlace con `#resumen` arranca arriba.
  - Queda un solo botón de infografía, el de la barra.
  - Si se toca «?», «Filtro» o «Infografía» antes de que cargue `tablero-plausible.js`, el toque queda guardado y se atiende al terminar de cargar.
  - La guía explica los chips de período, el filtro y las 4 pestañas.
  - Con un filtro activo, la oración de arriba describe lo filtrado y vuelve a la original al sacar el filtro.
  - «Visitas al sitio» sin dato ya no remite «a la tarjeta de arriba».
  - Debajo de los números se muestra contra qué días comparan las flechas.
- **Flechas rojas:** no era un error. Octubre (1–28) ya se comparaba contra el 03/09–30/09, la misma cantidad de días, y la baja es real (28 notas contra 32). Se aclara además que las notas de los últimos días todavía pueden sumar publicaciones.
- **Celular (≤ 480 px):**
  - La barra pasa de unos 248 px a unos 195 px, y al bajar quedan fijas solo las pestañas (unos 69 px).
  - Las 4 pestañas entran completas y los chips usan textos cortos («Mes ant.», «Elegir»).
  - Se ve el «● en vivo · hora».
- **Lo que no se hizo:** la «barra inferior con 4 secciones y menú ⋯» que mencionó Chrome no estaba en la especificación de Ignacio.
- **Pruebas:** 159 OK. Se probó en el navegador en 1280, 390 y 375 px.
- **Pestaña Notas restituida (pedido de Ignacio, mismo PR):**
  - Problema: en el #135 la tabla de notas había quedado al final de la pestaña Medios, para dejar 4 pestañas. Además, tocar una nota en el Resumen la usaba como filtro. Comparado con la versión anterior (pestaña Notas propia, y al tocar una nota se abría su detalle), parecía que la sección había desaparecido.
  - Notas vuelve a ser una pestaña propia, como antes. En celular entran las 5 pestañas.
  - Tocar una nota en «Qué salió» o en «ver todo» abre su detalle: cuántos medios la publicaron y el enlace de cada uno, empezando por el título.
  - Para filtrar por una nota sigue estando el botón «Filtro».
  - `#notas` vuelve a ser un enlace directo a esa pestaña.
  - Pruebas: 160 OK. Se probó en el navegador en 1280 y 375 px: la nota del 19/10 muestra «28 medios publicaron esta nota» y 28 enlaces.
- **Revisión completa con Claude en Chrome (mismo PR):**
  - **Clics del Resumen:** vuelven a mostrar de dónde sale el dato, como en el tablero anterior.
    - Medio, ciudad o región abren sus publicaciones con enlaces. Nota abre su detalle. Tema abre Notas filtrada. Red abre Redes filtrada.
    - Filtrar todo el Resumen queda en el botón «Filtro».
    - El detalle de una nota y la lista de publicaciones tienen «← Volver».
  - **Facebook JusNoticias aparecía «sin publicaciones» en la tarjeta Redes.** Causa: el nombre «JusNoticias (prensastjchubut)» contiene «stj» y se lo tomaba por la página STJ. Ahora se busca la palabra «STJ» suelta.
  - **Estado de las cuentas en el Resumen:** si la red responde en vivo, se muestra lo consultado. El estado guardado (p. ej. «STJ inactiva desde 22/04») queda marcado como «dato guardado».
  - **Visitas:** se distingue «Google no está configurado en esta versión» (la vista previa no tiene las credenciales) de «Google no respondió».
  - **Números con un filtro activo:**
    - «Notas publicadas» cambia de nombre con un filtro de medio, ciudad o región.
    - «Interacciones» avisa que no se filtra por medio.
    - «% con repercusión» compara en puntos.
  - **Otros detalles:**
    - Período con fechas al revés: se avisa.
    - Enlaces de Google Noticias: se nombran como tales.
    - Detalle de una nota: aclara cuando hay más enlaces que medios.
    - Fechas en formato dd/mm/aaaa.
    - Notas sin resultados: muestra un mensaje.
    - Infografía: tiene botón «Cerrar».
    - Redes: texto claro sobre la consulta completa.
    - Chips del celular más compactos.
  - **Pendiente de decisión de Ignacio (cambia qué se cuenta):**
    - Totales distintos entre secciones: 154 del Resumen, que incluye «a verificar», contra 136 verificadas en la pestaña Medios y en la infografía.
    - Examedia repetido como «examedia.com.ar».
    - Sedes de medios por verificar (0223, ElDoce.tv, Canal 4 Esquel, Chubut Hoy).
  - **Del entorno, no del código:** en la vista previa faltan el token de TikTok (TIKTOK_KV de Preview), las credenciales de Google y X_BEARER_TOKEN; en la oficial andan.
  - **Redes, sin publicaciones en 7 días:** consulta desde GitHub al sitio publicado. Meta, YouTube y TikTok devuelven como última publicación: Facebook 20/10, Instagram 15/10, YouTube 15/10 y TikTok 14/10. `data/redes2.json` no se actualiza solo desde el 23/10.
- **Decisiones de Ignacio, aplicadas en el mismo PR:**
  1. **Contar todas las publicaciones** (verificadas y a verificar) en todo el tablero.
     - La pestaña Medios, las listas con enlaces y la infografía usan el mismo criterio que el Resumen. Siguen exigiendo un enlace real.
     - Octubre queda en 154 publicaciones y 51 medios en el Resumen y en Medios. Cada fila sigue mostrando si está verificada.
  2. **Nombres repetidos unificados:** el tablero usa los alias del inventario (`alias_medios` en `armar_publico.py`). «examedia.com.ar» cuenta como Examedia. Los medios de octubre pasan de 53 a 51 por esos alias.
  3. **«Sede» pasa a decir «ciudad del medio»:** «Medios de Comodoro», «ciudad del medio sin confirmar». No se cargó ninguna ciudad nueva: hace falta confirmarla.
- **Redes: actualización automática de `data/redes2.json`** (`scripts/actualizar_redes.py`, en `actualizar.yml`).
  - Cada 4 h consulta `/api/redes` del sitio (30 días). Suma las publicaciones propias nuevas y actualiza sus cifras. Nunca borra ni pisa una cifra con «sin dato»; si falla, sigue.
  - Reconoce las filas viejas por red, fecha (±1 día) y comienzo del texto. La primera versión duplicaba porque la API recorta el texto a unos 26 caracteres.
  - Prueba desde GitHub sobre una copia: 38 consultadas, 16 nuevas (incluida la página STJ, que no estaba guardada), 19 actualizadas y ninguna duplicada.

## 2026-10-28 — Arreglo urgente: `actualizar.yml` quedó con un error de formato (Claude)

- **Qué pasó:** al fusionar el #136, el paso nuevo «Actualizar publicaciones propias en redes» tenía `run: … || echo "AVISO: …"` en una sola línea. El «: » rompe el formato YAML, así que GitHub marcó todo `actualizar.yml` como inválido. La corrida de 5442338 falló sin ejecutar nada y el relevamiento de cada 4 h quedó frenado.
- **Arreglo:** el `run:` pasa a bloque (`run: |`), sin cambiar nada más.
- **Prueba nueva:** ningún `run:` de una línea puede tener «: » suelto. Detecta el error en la versión rota y pasa con la arreglada.
- **Error mío:** la prueba local no validaba el formato de los workflows. Ahora sí.
- **Mismo PR, versión de los archivos de código:**
  - Problema: Ignacio seguía viendo el comportamiento viejo («Activa · responde en vivo», el clic filtraba) con el HTML nuevo. `_headers` impide guardar solo la página: `panel-vivo.js/.css` y `tablero-plausible.js/.css` podían quedar viejos en el navegador.
  - Arreglo: `armar_publico.py` los pide con `?v=<huella del contenido>`, que cambia cuando cambia el código.
  - Prueba nueva: el HTML público tiene la versión puesta.

## 2026-10-28 — Arreglos menores de la revisión (Claude)

- **Portada:**
  - «Ingresar al tablero completo» también aparece arriba, junto al período. Antes estaba solo al final, a unos 1.950 px.
  - «Atrás» vuelve a dejar en su lugar el botón que se tocó.
- **«Repercusiones entrando»:** el título de la nota va una sola vez y debajo cada medio que la publicó. Antes se repetía el mismo título muchas veces (en la prueba quedaron 6 títulos para 40 filas).
- **Redes:** una cifra que falta se muestra como «—», no como celda vacía (función `sinDatoGuion`).
- **X:** el mismo mensaje simple en todas las versiones: «la API de X pide créditos pagos; se usan los registros guardados».
- **Tabla de Notas en celular:** sin cambios, porque ya se muestra como fichas y a 375 px no se corre de costado. Lo que vio Chrome fue por probar con un marco dentro de la página.
- **Sin cambios a propósito:**
  - Visitas sigue consultando a Google al abrir la pestaña: gasta muy poca cuota y evita un clic.
  - Faltan las claves de TikTok, Google y X en la vista previa: es configuración de Cloudflare, no código.

## 2026-10-28 — Actualización de redes verificada y carga manual de X (Claude, opción 2 de Ignacio)

- **Actualización automática verificada:**
  - La corrida 40709052506 terminó bien y `data/actualizado.txt` quedó en 2026-10-28T15:17:45Z.
  - `data/redes2.json` pasó de 285 a 301 filas: las 16 publicaciones que faltaban, entre ellas la página STJ, la nota del 19/10 de Puerto Madryn y las del 20/10.
- **Comparado con los perfiles reales que pegó Ignacio:**
  - Facebook, Instagram, YouTube y TikTok no tienen publicaciones propias después del 20/10. En TikTok, el último video es del 14/10.
  - X sí tiene posts del 19 y del 23/10 que no estaban: X no se consulta porque su API cobra por consulta.
- **Carga manual de X:**
  - Nuevo `functions/api/x-manual.js`: lectura libre; para guardar pide la misma clave y la misma base que la revisión manual (`REVISIONES_CLAVE`, `REVISIONES_DB`). La tabla `x_publicaciones_manual` se crea sola.
  - Formulario «Cargar un post de X a mano» en la pestaña Redes: enlace, fecha, comienzo del texto, me gusta, respuestas, reposts y vistas. Una cifra vacía queda «sin dato», nunca 0.
  - El tablero suma esos posts al abrir. `scripts/actualizar_redes.py` los guarda en `data/redes2.json` cada 4 h, sin duplicar ni borrar.
- **4 posts de X cargados ya**, copiados del perfil por Ignacio, con las cifras sin dato hasta completarlas con el formulario:
  - 23/10 Panigadi (nota 14913);
  - 19/10 Quiroga y su respuesta en el mismo hilo;
  - 19/10 Puerto Madryn (nota 14884).

## 2026-10-29 — Permiso para que Claude fusione PR (Ignacio, #141)

- Desde el #135, el sistema de permisos bloqueaba que Claude fusionara PR («fusionar sin revisión»), aunque Ignacio diera el OK en el chat. Claude tampoco puede editar sus propios permisos (bloqueo por «auto-modificación»).
- Ignacio creó `.claude/settings.json` desde GitHub (#141). Permite solo dos comandos en este repo:
  - `gh api -X PUT repos/ACJ2026/redes-jusnoticias/pulls/*/merge …` (fusionar);
  - `gh api -X POST …/pulls/*/ccr/ready_for_review` (marcar listo).
- Vale desde la siguiente sesión de Claude.
- Las condiciones no cambian: fusionar solo con validar, pruebas-historial y Cloudflare en verde, y con el OK de Ignacio si el cambio toca qué se cuenta o cómo se detecta.
- Estado al 29/10: la actualización automática corre cada 4 h sin errores (última 11:19); #136 a #139 fusionados.
## 2026-10-29 — Redes: nuestras notas en las redes de otras cuentas, con el enlace a cada posteo (Claude, pedido de Ignacio)

- **Pedido:**
  - En Redes tienen que aparecer nuestras notas que un medio (u otra cuenta) publicó en sus redes, con el enlace a ese posteo, como en la pestaña Notas.
  - Antes aparecían enlaces y medios que no tenían nada que ver.
  - Al entrar se veían datos viejos.
- **Causa:**
  - La tabla «Quién compartió nuestras notas» mezclaba tres cosas:
    - coincidencias débiles («a verificar»: un par de palabras en común) con un enlace a una nota adivinada;
    - 16 cuentas sueltas sin posteo ni nota;
    - sustitutos (artículo web o perfil) en lugar del posteo.
  - El #140 de GPT arreglaba una sola columna.
- **Cambio:**
  - **Lista nueva por nota**, «Nuestras notas en las redes de otras cuentas»: cada nota del período y, debajo, cada posteo (red · cuenta · fecha · «Ver posteo ↗»).
  - **Solo entra lo comprobado:** que el posteo enlace la nota o repita su título completo («fuerte» en `functions/api/compartidos.js`; no se cambió ese criterio). Las débiles no se muestran.
  - **Se busca sola al abrir Redes** (idea del #140) y muestra «Actualizado a las hh:mm». Las respuestas quedan en caché 30 minutos.
  - **Se guarda lo comprobado:** `scripts/actualizar_redes.py` recorre la búsqueda cada 4 h y guarda los posteos «fuertes» en `data/redes2.json` como `propia: "No"`, con su enlace. Nunca borra ni duplica. Así no se pierden y aparecen apenas se abre la pestaña.
  - **No cambia ningún conteo:** los números de redes usan solo las cuentas propias.
- **Lo que no aparece:** las 18 publicaciones de terceros guardadas antes no tienen enlace al posteo (solo medio, nota y a veces el artículo web), así que no entran en esta lista.
- **Pruebas:** OK, con pruebas nuevas del actualizador. En el navegador, a 1280 y 375 px, con una búsqueda de prueba (una coincidencia fuerte y una débil), solo se muestra la fuerte, con su enlace.
- **Supera al #140 de GPT:** se recomienda cerrarlo.
- **Carga manual de posteos de otras cuentas, para cualquier red** (mismo PR, pedido de Ignacio; sin solicitud a Meta):
  - Facebook y TikTok no permiten leer cuentas ajenas por API.
  - Nuevo `functions/api/posteo-manual.js`: lectura libre; para guardar pide la misma clave y usa la misma base que la revisión manual (`REVISIONES_CLAVE`, `REVISIONES_DB`). La tabla `posteos_manuales` se crea sola.
  - La red se reconoce por el enlace, y la cuenta también cuando el enlace la trae (TikTok `@cuenta`, X, Facebook, Instagram). Se limpian los parámetros de rastreo. No acepta el enlace de nuestra propia nota.
  - Formulario «Cargar a mano un posteo de otra cuenta» en Redes: enlace, nota, cuenta y fecha (estas dos opcionales).
  - Lo cargado aparece enseguida bajo su nota y `scripts/actualizar_redes.py` lo guarda cada 4 h en `data/redes2.json` (`propia: "No"`, «carga manual en el tablero»).
  - Pruebas nuevas. Probado en el navegador a 1280 y 375 px.

## 2026-10-29 — Redes: mensaje claro, publicaciones anteriores y dos fallas de la búsqueda (Claude)

- **Qué vio Ignacio:** la lista nueva aparecía vacía y sin explicación.
- **Diagnóstico** desde GitHub contra el sitio publicado: la búsqueda devolvió 4 candidatas «a verificar» y ninguna fuerte. Tres no tenían nada que ver; una sí (escolarización de la niña, @metadatanoticias), pero coincidía solo en 3 de 4 palabras. Además había tres fallas:
  1. **YouTube (canales de medios)** se rompía siempre por un error de tipeo («revisadas is not defined»). Corregido.
  2. **Facebook (búsqueda pública):** una fecha mal formada en un resultado («Invalid time value») tiraba abajo la búsqueda de la nota. Corregido.
  3. **Instagram:** Meta corta por límite de consultas («(#4) Application request limit reached»): de 6 tandas, 5 quedaron sin revisar. No se corrigió; queda anotado como limitación.
- **Mensaje simple en la sección:**
  - La búsqueda automática revisa solo Instagram y YouTube; Facebook y TikTok se cargan a mano.
  - Solo aparece con enlace un posteo que enlaza la nota o repite su título completo.
  - Lo registrado antes del 29/10 no tiene el enlace al posteo.
- **Publicaciones anteriores:** las registradas sin enlace al posteo vuelven a verse, debajo de su nota, como «Registrado sin enlace al posteo: …». No se inventa ningún enlace.
- **Criterio sin cambiar:** sigue «fuerte» = enlace a la nota o título completo. Cambiarlo requiere el OK de Ignacio (regla 5).

## 2026-10-30 — Redes simple: una tabla como la de Notas (Claude, plan aprobado por Ignacio)

- **Pedido de Ignacio:** la sección era confusa. Quería ver qué notas publicó un medio en sus redes, cuántas, de qué cuenta y el enlace a cada posteo. Pidió también un botón para aprobar, como en Notas.
- **Pantalla nueva** (va primera en Redes):
  - Una línea: «Se busca solo: Instagram · YouTube | A mano: Facebook · TikTok · X».
  - Botones «+ Agregar posteo» (abre el formulario) y «Buscar ahora».
  - Tabla: Nota · Fecha · Posteos en redes. Al tocar una nota se ve cada posteo: «Red · cuenta · fecha · Ver posteo ↗». La nota más reciente aparece abierta.
  - **Para revisar:** los posteos parecidos (que no enlazan la nota ni repiten su título) se muestran aparte, con el botón «Confirmar». No se cuentan hasta que alguien los confirma. Confirmar los guarda con la carga manual (misma clave), y desde ahí el relevamiento los suma cada 4 h. No hay «Descartar»: lo que no se confirma no se cuenta.
  - Lo técnico (errores, analizador de enlaces, búsqueda asistida, explicación del criterio) quedó plegado en «Detalle técnico».
  - Las tarjetas de nuestras propias cuentas quedan debajo, con el título «Nuestras propias cuentas».
- **Pestaña Notas:** el detalle de cada nota muestra también sus posteos en redes de otras cuentas.
- **Instagram dirigido** (`functions/api/compartidos.js`, fuente `ig-dirigida`):
  - Primero revisa las cuentas de Instagram de los medios que ya publicaron en su web alguna nota de los últimos 10 días (hasta 12 cuentas, de la nota más reciente a la más vieja).
  - La búsqueda general ya no repite esas cuentas. Son menos consultas a Meta, y lo más probable se revisa antes de que Meta corte por límite.
- **Criterio sin cambiar:** sigue siendo «fuerte» un posteo con enlace a la nota o con el título completo (regla 5).
- **Comprobado:**
  - Pruebas en verde, incluida la nueva `tests/test_compartidos_dirigida.py`.
  - Probado en el navegador a 1280 y 375 px, sin desborde horizontal.

## 2026-10-30 — Redes: se sacan los «para revisar» (Claude, aviso de Ignacio)

- **Qué vio Ignacio:** en «Para revisar» aparecieron 6 posteos de Instagram (@anbariloche, @radio3_cadenapatagonia, @chacodiapordia, @lu20radio_chubut, @tv12misiones, @el10tv). Ninguno era de una nota nuestra.
- **Causa:** eran coincidencias de palabras sueltas del título. Nunca se contaron, pero mostrarlas confundía.
- **Arreglo:** la sección muestra solo los posteos comprobados, es decir los que enlazan la nota o repiten su título completo, y los cargados a mano. Se quitó el botón «Confirmar» de los parecidos. «+ Agregar posteo» sigue igual.
- **Criterio de lo que se cuenta:** sin cambios.

## 2026-10-30 — Redes: nuestras publicaciones con su enlace (Claude, revisión completa pedida por Ignacio)

- **Qué se vio:** ninguna publicación propia guardada en `data/redes2.json` (Facebook, Instagram, X, YouTube) tenía el enlace al posteo. Por eso la tabla «Publicaciones del período» no podía abrirlas.
- **Causa:** `functions/api/redes.js` no le pedía a Meta el enlace de cada publicación (`permalink_url` en Facebook, `permalink` en Instagram) y no armaba el de YouTube.
- **Arreglo:**
  - La API ahora trae el enlace de cada publicación de Facebook, Instagram y YouTube. TikTok ya lo traía.
  - `scripts/actualizar_redes.py` agrega el enlace a una fila guardada solo si le faltaba. Nunca cambia uno ya guardado ni borra filas.
  - No cambia qué se cuenta.
- **Pruebas nuevas** en `tests/test_actualizar_redes.py`.
- **Revisión completa (diagnóstico del 30/10 contra el sitio publicado):**
  - Nuestras redes responden bien: Facebook (26 publicaciones en 30 días), Instagram (8), YouTube (3) y TikTok (2). Ninguna dio error.
  - **Instagram de otras cuentas funcionó entero:** todas las tandas respondieron, unas 2.100 publicaciones de unas 64 cuentas, sin corte de Meta. Dos cuentas de la lista no existen (@chubutdigital, @milpatagonias).
  - **Resultado:** ningún posteo «fuerte». De 16 parecidos, solo 1 era nuestro: @metadatanoticias, escolarización de la niña, que coincidía en 3 de 4 palabras. Los otros 15 eran de otro tema; la mayoría se pegaban a las notas «Adopciones: Convocatoria Pública…», cuyo título es muy genérico.
  - **YouTube (canales de medios):** con 20 canales por tanda se pasaba del límite de Cloudflare («Too many subrequests»). Se baja a 12 por tanda. Varios canales de la lista no existen.
  - Instagram (etiquetas) sigue sin permiso de Meta.
  - X y la carga manual de posteos no tienen nada cargado todavía en el formulario. Los 4 posts de X guardados se habían cargado directo en los datos.
- **Pendiente de decisión de Ignacio (regla 5):** mostrar como «para confirmar» solo los parecidos que vengan de la cuenta de un medio que ya publicó esa misma nota en su web. Con este diagnóstico, eso habría dejado el de Metadata y descartado los 15 ajenos.

## 2026-10-30 — Redes: «para confirmar» solo de medios que ya publicaron la nota (Claude, OK de Ignacio)

- **Decisión de Ignacio:** un posteo parecido (palabras del título en común, sin enlace a la nota ni título completo) se muestra con el botón «Confirmar» solo si viene de la cuenta de un medio que ya publicó esa misma nota en su web.
- **Cómo funciona:**
  - `functions/api/compartidos.js` marca esos posteos con `medio_publico_nota`. Para saberlo cruza la cuenta (Instagram o canal de YouTube de `cuentas_monitoreo.json`) con los medios que publicaron la nota en `rep2.json`, con enlace y confianza no «Baja».
  - El tablero muestra solo los marcados. Los demás parecidos siguen sin mostrarse.
  - No se cuenta nada hasta confirmarlo. Confirmar lo guarda con la carga manual (misma clave) y el relevamiento lo suma cada 4 h.
- **Prueba con los 16 parecidos del diagnóstico de hoy:** queda solo el de @metadatanoticias (escolarización de la niña), que sí era nuestro. Los 15 ajenos quedan afuera.
- **Pruebas nuevas** en `tests/test_compartidos_dirigida.py`. Probado en el navegador a 1280 y 375 px.

## 2026-10-30 — Nota 14943: se descartan 4 publicaciones del inicio del juicio (Claude, pedido de Ignacio)

- Argentar Noticias, Canal 12, Radio 3 Cadena Patagonia y Prensa Mercosur figuraban como «verificadas» en la nota del veredicto del crimen de Nieves (30/10), pero son notas del 28-29/10 sobre el comienzo del juicio.
- Se cargan como «descartar» en `data/revision_manual.json`. No se borra ninguna fila.
- La causa de fondo se corrige en el PR del buscador (ventana desde el día de la nota).
## 2026-10-30 — Buscador: nada anterior a la nota y coincidencias por tema al verificador (Claude, OK de Ignacio)

- **Qué se vio:** la nota 14943 (veredicto del crimen de Nieves, 30/10) mostraba 4 medios «verificados» (Argentar Noticias, Canal 12, Radio 3 Cadena Patagonia y Prensa Mercosur). Las 4 eran notas del 28 y 29/10 sobre el **inicio** del juicio, no sobre nuestra nota.
- **Causa:**
  1. La ventana aceptaba publicaciones desde **un día antes** de la nota.
  2. En la lectura directa de WordPress, un título parecido con redacción propia contaba con confianza «Media» (verificada) sin comprobar el texto. Mismo caso, otra etapa.
- **Arreglo en `scripts/actualizar.py`:**
  - La ventana empieza **el día de la nota** en `match`, `cerca`, `revisar_texto`, `verify`, `gmatch`, `mejor_nota_por_texto` y el filtro de Google/Bing. LU17 mantiene su ventana propia (fecha estimada).
  - En WordPress, si el título coincide pero el texto no copia la nota, no la cita y no hay evidencia de la misma nota (`evidencia_misma_nota`), la fila queda como «coincidencia temática (a verificar)». El verificador la abre y la confirma o la excluye, como ya hacía con las de buscadores.
- **Alcance:** hacia adelante. Las filas ya guardadas se conservan; las 4 de la nota 14943 se descartan aparte en `data/revision_manual.json`.
- **Medición previa:** de las 9 filas de este tipo de los últimos 12 días, al menos 6 eran de otro tema (además de las 4 de Nieves, dos de la nota 14648 y una de la 14913).
- **Pruebas nuevas:** `tests/test_ventana_nota.py` (6). Suite completa: 199 OK.

## 2026-10-30 — Cierre de PR viejos (Claude, OK de Ignacio)

- Se cerraron 14 PR abiertos que habían quedado superados por lo que ya está en `main` (#136 a #148): #36, #37, #43, #44, #45, #46, #47, #67, #88, #94, #117, #123, #124 y #140.
- Cada uno tiene un comentario que explica el motivo. Las ramas no se borraron: se pueden reabrir si hace falta algo.
- No queda ningún PR abierto.

## 2026-10-30 — Notas: un mismo medio no se cuenta dos veces (sitio propio y Google) (Claude, pedido de Ignacio)

- **Qué vio Ignacio:** en la última nota (14943, crimen de Nieves) Diario Jornada aparecía dos veces: una con el enlace de su sitio y otra que había llegado por Google Noticias. Había otro caso igual.
- **Causa:**
  - A las 14:15 se confirmó con el botón del tablero el Diario Jornada que había llegado por Google. La confirmación guardó la dirección real, pero sin «www» y con un «_» de más al final.
  - En la actualización de las 14:55, el buscador encontró la misma nota en el sitio de Jornada, con «www». Como las direcciones no eran idénticas, el tablero sumó la confirmación como una fila más.
  - El otro caso es El Chubut en la nota 14913 (Panigadi): la confirmación desde Google era el enlace del 23/10 y en los datos ya estaba la misma nota del 25/10.
- **Arreglo** (en `templates/tablero.html`; `data/rep2.json` no se toca):
  - Si un medio tiene la misma nota con el enlace de su sitio y con el de Google Noticias, se deja el del sitio y se quita el de Google.
  - Si solo está el de Google Noticias, se deja ese.
  - La misma dirección con y sin «www» (o con parámetros de rastreo) es una sola publicación.
  - Una confirmación con el botón, si el medio ya tiene esa nota con el enlace de su sitio, se aplica a esa fila en lugar de sumar otra.
  - Dos notas distintas del mismo medio, o de otro medio, no se tocan.
- **Comprobado:**
  - En el navegador, con los datos reales y esa confirmación: antes Diario Jornada salía dos veces («La tabla tiene 11 enlaces…»), ahora una.
  - Pruebas nuevas en `tests/test_sin_duplicado_google.py`.

## 2026-11-03 — El relevamiento se frenó desde el 2/11: arreglo de la fila de LU17 en la nota 14356 (Claude)

- **Qué vio Ignacio:** el tablero decía «Última actualización: 2/11 a las 03:18» y avisaba que los datos tenían más de 24 horas.
- **Qué pasó:** desde el 2/11 a las 06:44 fallaron 7 corridas seguidas y la octava se cortó. Motivo real: «ERROR: faltan 3 publicaciones históricas de notas vigentes. nota_id=14356 | medio=LU17».
- **Causa:**
  - En la corrida del 2/11 03:18, el verificador reemplazó el enlace de esa fila de LU17 por la dirección completa: `…/147889/juicio-por-la-muerte-de-maradona-…`.
  - `scripts/actualizar.py` tiene una lista de palabras de falsos positivos (`FP`) que incluye «maradona». Las filas cuyo enlace coincide se sacan y tampoco se reincorporan desde el historial.
  - La fila ya estaba excluida del conteo («Baja»): es una nota sobre Maradona asociada por error a la del juicio de los motociclistas. Al caerse, el control de historial (`verificar_historial.py`) frenó todo, como corresponde.
- **Arreglo, para que no vuelva a pasar (pedido de Ignacio):**
  - Una fila ya guardada cuyo enlace coincide con `FP` no se borra más: queda excluida del conteo («Baja»).
  - Lo nuevo que coincide con `FP` se sigue descartando como antes.
  - El control de historial ya no puede frenarse por esto. No se borra historial y no cambia lo que se cuenta (simulación: 1.122 contadas con y sin el cambio).
- **Comprobado:**
  - Simulación con los datos reales: sin el arreglo faltan 3 (igual que en GitHub); con el arreglo, 0.
  - Prueba nueva en `tests/test_conservar_historial.py`.
- **Pendiente de confirmar:** que la corrida que dispara la fusión termine bien y que `data/actualizado.txt` tenga la fecha nueva.


## 2026-11-04 — El repositorio queda público (Claude, decisión de Ignacio)

- **Contexto:** el 26/10 el repositorio pasó a público porque se habían agotado los 2.000 minutos mensuales de GitHub Actions de los repos privados; había quedado pendiente volver a privado cuando se renovara el cupo.
- **Decisión de Ignacio:** dejarlo **público**. Con el relevamiento cada 4 horas el consumo ronda los 2.000 min/mes, justo en el límite: en privado se volvería a frenar en meses con muchas pruebas. El repositorio no guarda secretos (las claves están en los secretos de GitHub y Cloudflare) y el tablero ya es público.
- **Consecuencia:** no se cambia el cron ni la visibilidad. Se actualizaron `README.md` y `docs/CLOUDFLARE_PAGES.md`, que todavía decían que el repositorio era privado.
- **Regla que se refuerza:** no guardar en el repositorio secretos, correos, contraseñas ni datos de causas.

## 2026-11-04 — La actualización de las 14:38 se cortó por tiempo: tope al verificador (Claude)

- **Qué vio Ignacio:** no había actualización nueva desde las 11:39.
- **Qué pasó:** la corrida programada de las 14:38 se canceló sola al llegar a los 50 minutos (`timeout-minutes: 50`). Según el registro, el relevamiento terminó bien en 31 minutos («OK notas 292 publicaciones 1654»). Después, el verificador de candidatas (`scripts/verificar_publicaciones.py`) siguió 19 minutos más leyendo sitios de medios y no llegó a terminar. No se guardó nada y no se perdió nada. Lo mismo había pasado el 3/11 a las 10:56.
- **Arreglo:**
  - El verificador tiene un tope de 12 minutos (variable `VERIFICAR_TOPE_SEGUNDOS`). Lo que no entra queda igual, «A verificar», y se revisa en la próxima corrida.
  - Ahora revisa primero las notas más nuevas. Antes recorría siempre en el mismo orden, así que si las primeras eran lentas, las últimas nunca llegaban.
  - No cambia qué se cuenta ni cómo se verifica.
- **Prueba nueva** en `tests/test_verificar_publicaciones.py`.
- **Pendiente de confirmar:** que la corrida que dispara la fusión termine bien y deje la fecha nueva en `data/actualizado.txt`.

## 2026-11-04 — Actualización robusta: que una falla puntual no frene todo (Claude, OK de Ignacio)

- **Pedido de Ignacio:** solucionarlo «de una vez por todas». En la semana la actualización se frenó dos veces por causas distintas: una fila de LU17 que se caía (2-3/11) y el límite de tiempo (3 y 4/11).
- **Tres cambios:**
  1. **El historial se repara solo.** Nuevo `scripts/reincorporar_historial.py`: antes del control de historial, vuelve a poner cualquier publicación histórica que la corrida haya perdido, tal como estaba guardada y con su misma confianza. No se borra nada y no cambia lo que se cuenta. El control (`verificar_historial.py`) sigue como última barrera. También corre en «en-seco».
  2. **90 minutos en vez de 50** (`timeout-minutes`) en «Actualizar tablero» y en «en-seco». El repositorio es público desde el 3/11, así que GitHub no cobra los minutos.
  3. **Aviso por mail si fallan 2 seguidas.** Nuevo trabajo `avisar` en `actualizar.yml`: abre en GitHub el aviso «La actualización automática del tablero está frenada», que llega por mail a Ignacio. Cuando una actualización vuelve a andar, lo cierra solo. No usa Claude ni gasta crédito.
- **Comprobado:**
  - Con el caso real del 2/11, faltaban 3 claves de LU17 (nota 14356); la fila se reincorpora («Baja») y el control queda en 0.
  - Pruebas nuevas en `tests/test_reincorporar_historial.py`. Suite completa OK.


## 2026-11-04 — Regla de orden de chats por proyecto (Claude, pedido de Ignacio)

- Se suma a `CLAUDE.md` y `AGENTS.md` la sección «Orden de chats»: cada chat es de un proyecto («Tablero ·», «Jurisprudencia ·», «AME ·», «Trading ·», «Personal ·»). Lo que corresponde a otro proyecto se deriva a su chat con `send_message`, o se crea uno, y se avisa a Ignacio.
- Solo documentación: no cambia el relevamiento ni el tablero.

## 2026-11-04 — Nota 14960: se suman ADN Sur y El Patagónico (Claude, pedido de Ignacio)

- **Qué vio Ignacio:** en Google Noticias, junto a nuestra nota «Comodoro Rivadavia: seleccionaron al jurado para un juicio por abuso sexual agravado contra una niña», aparecían Comodoro 24, ADN Sur y El Patagónico. El tablero tenía Comodoro 24 (más Argentar, Del Mar Digital, Radio 3 y Jornada), pero no ADN Sur ni El Patagónico.
- **Por qué no estaban:** los dos titularon con palabras propias («Un hombre irá a juicio por abusar de la hija de su pareja…» y «Abusó siete años de la hija menor de su pareja»), así que el buscador no los asoció a la nota.
- **Comprobado** con el diagnóstico de solo lectura en GitHub (desde la sesión de Claude esos sitios no se pueden abrir): los dos cuentan la misma audiencia (Voir Dire del 2/11, 12 titulares y 2 suplentes, debate el 5 y 6/11, pese al feriado). ADN Sur acredita «Foto: JusNoticias».
- **Cargados como «confirmar»** en `data/revision_manual.json`. Se aplican en la próxima actualización automática.
- No cambia cómo se detectan las publicaciones.

## 2026-11-06 — Justicia.ar entra al buscador (Claude, OK de Ignacio)

- **Qué vio Ignacio:** en Google, la nota 15005 (Banfi, capacitación en justicia restaurativa, 5/11) aparecía en justicia.ar, Cholila Online, El Patagónico y Diario Crónica. El tablero solo tenía Comodoro 24 y Noticias PMY.
- **Diagnóstico** (leído en GitHub, desde la sesión de Claude esos sitios no se abren):
  - **justicia.ar:** copia textual (98 % del cuerpo). No entraba por dos motivos: el código lo excluía a propósito desde la migración del 20/10 (misma lista que JusNoticias y el Poder Judicial, sin motivo anotado), y ningún buscador lo devuelve (Google Noticias y Bing dan 0). Tampoco tiene RSS ni mapa del sitio.
  - **Cholila Online, El Patagónico y Diario Crónica:** publicaron el 4/11 entre las 18:00 y las 19:43, unas 15 horas **antes** que nuestra nota (5/11 10:13). Desde el 30/10 no se acepta nada anterior a la nota. Además, los textos de El Patagónico y Crónica comparten poco con el nuestro (frases 2-9 %).
- **Arreglo (parte 1 aprobada por Ignacio; el botón para cargar a mano lo rechazó: el buscador es el tablero):**
  - Justicia.ar sale de la lista de excluidos.
  - Lectura nueva en `scripts/actualizar.py`: sus novedades se abren por número, que es correlativo. En cada corrida se toma el número más alto de la portada y se revisan las últimas 60 (título, fecha «5 de noviembre de 2026» y enlace). Se comparan con nuestras notas igual que los demás medios.
  - Prueba nueva: `tests/test_justicia_ar.py`.
- **Pendiente de decisión de Ignacio:** qué hacer con lo publicado la tarde anterior a nuestra nota.
- **06/11 — Primera corrida con justicia.ar (falló antes de guardar, no se perdió nada):**
  - La lectura directa anduvo: «Justicia.ar novedades 57 | coinciden por título 6 | cerca 2».
  - Falló la prueba `test_coincidencias_genericas_de_mujeres_rurales_no_se_cuentan_como_confirmadas`. Al sacar justicia.ar de la lista `NO`, también entraron sus resultados de Google Noticias, y uno de la nota 14851 quedó contado sin verificar el texto.
  - **Arreglo:** justicia.ar vuelve a la lista `NO`, que solo filtra los resultados de Google y Bing. Entra únicamente por su lectura directa, que compara título y texto con la nota.
- **Decisión de Ignacio (opción B):** sigue la regla del 30/10. Lo publicado antes que nuestra nota no se cuenta, aunque sea la tarde anterior. Por eso Cholila Online, El Patagónico y Diario Crónica no cuentan para la nota 15005.

## 2026-11-10 — Medios del historial pasan solos a lectura directa (Claude, OK de Ignacio)

- **Qué vio Ignacio:** en Google, la nota 15016 (estudiantes de Madryn y juicio por jurados, 5/11 11:58) aparecía en Vivo Trelew y Madryn Ahora, y el tablero no los tenía.
- **Diagnóstico:**
  - Vivo Trelew publicó el 5/11 a las 11:31, 27 minutos **antes** que nuestra nota, y con redacción propia (0 % de frases en común). Por la regla vigente (opción B, nada anterior a la nota) no cuenta.
  - Madryn Ahora no tiene RSS, mapa del sitio ni WordPress abierto: no se puede leer directo.
  - Google los muestra porque busca por tema; el tablero cuenta solo lo que difunde nuestra nota.
- **Hueco encontrado:** algunos medios que ya publicaron notas nuestras no estaban en la lista de lectura directa. Solo se encontraban si Google o Bing los mostraban.
- **Arreglo:**
  - Nueva función `sumar_medios_del_historial` en `scripts/actualizar.py`. En cada corrida, todo medio con una publicación contada y enlace directo en `data/rep2.json`, que todavía no se lea directo, entra solo al registro (`data/fuentes_descubiertas.json`, estado «visto_en_historial»).
  - Desde ahí, el tablero detecta si es WordPress y lo lee como a los demás. Si no lo es, lo busca por RSS o mapa del sitio.
  - Con los datos de hoy suma 5: Vivo Trelew, La Tecla Patagonia, Diario UNO, 0223 y Elonce.
  - No cambia qué se cuenta: solo dónde se busca.
- **Corrección:** en la conversación había dicho por error que Chubutline, El Valle Online, Madryn Urbana y Revista Quórum solo se buscaban por Google. Ya se leen directo: son WordPress descubiertos.
- **Prueba nueva:** `tests/test_medios_del_historial.py`.

## 2026-11-10 — Metadata Noticias: lectura por RSS cuando su WordPress corta (Claude, pedido de Ignacio)

- **Qué vio Ignacio:** en Google, la nota 15005 (Banfi) aparecía en Metadata Noticias y en suractual.com.ar, que el tablero no tenía. Ya estaban El Chubut, Comodoro 24, Noticias PMY, Examedia y Justicia.ar.
- **Diagnóstico:**
  - **Metadata Noticias:** la lectura directa **falló 115 corridas seguidas** (`estado_medios.json`: «Fuente temporalmente no disponible»). Su sitio corta con «429 demasiados pedidos» después del primer pedido. El lector de WordPress pide 8 páginas en paralelo, lo bloquean y se pierde el medio entero. Su RSS sí responde: 10 notas por página con el texto completo, y se pueden pedir 3 páginas espaciadas (casi un día).
  - **suractual.com.ar:** responde «403 prohibido» a cualquier lectura automática, y Google Noticias no lo muestra. No se puede leer desde el tablero.
- **Arreglo** (`scripts/actualizar.py`):
  - Si la lectura de WordPress de un medio falla, ese medio pasa a la lectura por RSS en la misma corrida.
  - El RSS guarda el texto completo de cada nota (`content:encoded`), y ese texto se usa para comparar sin volver a pedir cada página.
  - Un RSS de WordPress se lee en 3 páginas, con 3 segundos entre una y otra.
  - No cambia qué se cuenta.
- **Límite:** lo de Metadata se recupera hacia adelante. Su nota de Banfi (alrededor del 7/11) ya no está en las 3 páginas del RSS.
- **Pruebas nuevas:** `tests/test_wp_a_rss.py`.

## 2026-11-10 — Redes: se suman las cuentas de Instagram de Comodoro 24 y Noticias PMY (Claude, pedido de Ignacio)

- **Pregunta de Ignacio:** ¿las redes están bien?
- **Nuestras redes (consulta en vivo):** Facebook, Instagram, TikTok y YouTube responden sin errores. La última publicación es del 5/11 y las APIs lo confirman, así que no es una falla de carga. X sigue siendo a mano.
- **Redes de otras cuentas:**
  - En Google aparecían las notas de Banfi en el Instagram de Comodoro 24 (@comodoro.24) y de Noticias PMY (@pmynoticias). Esas cuentas **no estaban** en `data/cuentas_monitoreo.json`: de esos medios solo había Facebook y X, que no se pueden leer por API.
  - Se agregan las dos cuentas.
  - Algunas tandas de la búsqueda dieron «503» en la consulta de diagnóstico, que pidió todas las tandas seguidas.
  - Instagram (etiquetas) sigue sin permiso de Meta.
- No cambia el criterio: un posteo cuenta si enlaza la nota o repite su título completo, o queda «para confirmar» si viene de un medio que publicó la nota en su web.
- **10/11 — Primera corrida con el arreglo:**
  - Metadata **siguió sin leerse**. Su WordPress falló («429») y, al pasar al RSS segundos después, el sitio ya lo tenía bloqueado («sin lista de noticias legible»).
  - Además la corrida 272 falló al guardar: chocó con la 271 en `data/*.json`. Había quedado en espera detrás de la 271 y, al arrancar, bajó el commit que la disparó, sin los datos que la 271 acababa de guardar. No se perdió nada.
- **Arreglo:**
  - Un WordPress que viene fallando seguido (3 o más veces) o que ya anduvo por RSS (`usar_rss` en `estado_medios.json`) va directo al RSS, sin pasar por su API.
  - `actualizar.yml` baja la rama al momento de arrancar (`ref: ${{ github.ref }}`). La concurrencia no cambia (`cancel-in-progress: false`).

## 2026-11-12 — Prueba: clasificar comentarios de Facebook con Gemini Decision 1 (Claude, pedido de Ignacio)

- **Qué:** página de prueba nueva `/api/comentarios-prueba?clave=…` (la misma clave de los botones de revisión). Lee los comentarios de las últimas 5 publicaciones de Facebook de JusNoticias (hasta 50 en total) y le pregunta a Gemini Decision 1, por cada uno: tono (positivo / neutro / negativo), tema (decisión judicial / demoras / atención / la nota / otro) y si alguien tiene que mirarlo.
- **Qué no hace:** no guarda nada, no toca `data/*.json` ni cambia lo que cuenta el tablero. No muestra nombres de quien comenta.
- **Configuración:** secreto `GEMINI_API_KEY` en Cloudflare Pages (Producción), cargado por Ignacio el 12/11. Proyecto de Google AI Studio «Default Gemini Project», nivel gratuito.
- **Pruebas:** `tests/test_comentarios_prueba.mjs` (sin clave no llama a nada, la clave de Google no aparece en errores, texto escapado, comentarios vacíos no se mandan). Se suma a `validar-tablero.yml`.
- **Pendiente:** ver resultados reales con Ignacio antes de decidir si se suma al tablero. Instagram probablemente necesite otro permiso de Meta.
- **12/11 — Sin clave (pedido de Ignacio):** la página de prueba se abre sin clave (`/api/comentarios-prueba`). Para no gastar consultas de más, el resultado queda 10 minutos en la caché de Cloudflare. Los comentarios ya son públicos en Facebook y la página no se indexa en buscadores.
- **12/11 — Primera prueba real y ajustes (pedido de Ignacio):** en las últimas 5 publicaciones había 1 solo comentario; el tono salió bien (negativo, 90%), pero el tema cayó en «Otro» porque hablaba de la independencia de los jueces. Cambios: se miran las publicaciones de los últimos 30 días (solo se muestran las que tienen comentarios), se suma el tema «Independencia de jueces y fiscales» y «¿Mirarlo?» incluye acusaciones o insinuaciones contra personas con nombre o apellido.
- **12/11 — Facebook: 3 comentarios en 30 días, todos bien clasificados.** Como en Facebook casi no se comenta, Ignacio eligió sumar **Instagram** a la prueba. Se leen los comentarios de las publicaciones de @jus_chubut de los últimos 30 días con `META_TOKEN` e `IG_USER_ID`. Si Meta no da permiso para leer comentarios (probablemente falte `instagram_manage_comments`), la página muestra el error en cada publicación y Facebook sigue funcionando.

## 2026-11-13 — Auditoría del tablero y limpieza de herramientas manuales (Claude, OK de Ignacio)

- **Auditoría:** documento para el área de Planificación y Gestión del STJ (programa de calidad): cómo funciona el tablero, qué anda bien, problemas, funciones poco relevantes y propuestas. Datos al 12/11/2026: 297 notas, 1.253 publicaciones en 94 medios, 68 % de notas con repercusión; 94 % de actualizaciones exitosas desde el 4/11.
- **Ignacio aprobó sacar** (filas «Sacar» de la auditoría):
  - Formulario «Cargar un post de X a mano» (sin cargas desde octubre; la API de X es paga).
  - Botón «+ Agregar posteo» y su formulario (el tablero busca solo).
  - «Analizar enlace» (`functions/api/analizar-enlace.js` borrado).
  - «Búsqueda asistida en todas las redes».
  - Archivos viejos: ruta de Vercel (`api/`, `vercel.json`), `antes.html` y `tablero_interno/`. Se quitaron sus chequeos de `actualizar.yml`, `test-historial.yml` y `validar-tablero.yml` (no se tocó la concurrencia).
- **Qué no cambia:** no se borra historial ni cambia qué se cuenta. Los posts de X y los posteos de otras cuentas ya cargados se siguen mostrando (`/api/x-manual` y `/api/posteo-manual` por GET siguen). «Confirmar» de los posteos «para confirmar» de Redes sigue guardando.
- **Pendiente de decisión de Ignacio:** unificar secciones repetidas (estado en vivo, rankings, ayuda, historial de redes), Facebook STJ solo como historial, prueba de Gemini, ciudades de 57 medios.
- **Pruebas:** 219 OK (se adaptaron las que exigían los formularios sacados y se sumó una que comprueba que no vuelvan y que el historial se siga cargando). Probado en el navegador en 1280 y 375 px, sin errores.

## 2026-11-13 — Reporte mensual para imprimir (Claude, OK de Ignacio, mejora 4 de la auditoría)

- **Qué:** botón «Reporte» en la barra del tablero. Se elige un mes (por defecto, el último mes completo) y se abre una página lista para imprimir o guardar en PDF.
- **Contenido:** indicadores del mes comparados con el anterior (notas, % con repercusión, publicaciones, medios, medios por nota, % que nombra a JusNoticias, % de copia textual), tabla por tipo de nota, los 5 medios que más publicaron, las 5 notas que más circularon, cuánto tardan los medios (cuando haya `fecha_medio`) y cómo leerlo.
- **Mismos números que el tablero:** usa `calc()` del tablero (`publico/reporte.js`); probado con octubre: 30 notas, 22 con repercusión (73 %), igual que en pantalla.
- **Redes:** no entran; se informarán después de su auditoría (pedido de Ignacio).
- **No guarda nada** ni cambia qué se cuenta. Un dato que falta se muestra «—».
- **Pruebas:** `tests/test_reporte_mensual.py` (4). Probado en el navegador en 1280 y 375 px, sin errores.
## 2026-11-13 — Ciudades de 14 medios, sacadas de sus propios sitios (Claude, OK de Ignacio, mejora 3 de la auditoría)

- **Cómo:** un flujo de solo lectura en GitHub (rama `claude/diagnostico-ciudades`, salida en `diagnostico-ciudades-salida`) leyó la portada y las páginas de contacto de los 31 medios «por verificar» que tienen publicaciones contadas.
- **Se cargaron 14** en `data/medios_inventario.json`, con `_manual` y la fuente textual en `observaciones`: Aire Libre FM (Río Grande), Mil Patagonias (Comodoro Rivadavia), Justicia.ar (cobertura nacional), Río Negro (General Roca), 0223 (Mar del Plata), Ámbito, Página/12, Perfil y TN (Ciudad Autónoma de Buenos Aires), Contextos Fueguinos (Ushuaia), Diario UNO (Las Heras), diariocronica.com.ar (Comodoro Rivadavia), ElDoce.tv (Córdoba) y MejorInformado (Neuquén).
- **No se inventó ninguna:** los 17 medios sin dirección en su sitio siguen «por verificar» (entre ellos Chubutline, Madryn Urbana, Diario El Sureño, Infobae y Canal 4 Esquel). Una característica telefónica sola no alcanzó.
- **Regiones:** Río Grande y Ushuaia pasan a «Patagonia fuera de Chubut» (antes caían en «resto del país»).
- **No cambia qué se cuenta.** Por verificar: de 57 a 43.
## 2026-11-13 — Se guarda la fecha en que publicó cada medio (Claude, OK de Ignacio, mejora 2 de la auditoría)

- **Qué:** cada publicación nueva guarda `fecha_medio`, la fecha que informa la fuente (WordPress, RSS, mapa del sitio o buscador). Sirve para medir cuánto tarda una nota en circular.
- **Hacia adelante (regla 10):** solo para notas desde el 13/11/2026 (`FECHA_MEDIO_DESDE`). No se completan notas anteriores.
- **No se inventa:** sin fecha válida no se guarda nada. Una fecha anterior a la nota tampoco se guarda. LU17 queda afuera porque su fecha es estimada.
- **No cambia qué se cuenta** ni cómo se detecta.
- **Pruebas:** `tests/test_fecha_del_medio.py` (4). 223 OK.

## 2026-11-13 — Auditoría de Redes: cambios aprobados por Ignacio (Claude)

- **Auditoría:** documento «Auditoría de Redes del tablero» (PDF y Word), con datos consultados en vivo el 13/11 desde GitHub (rama `claude/diagnostico-redes`, salida en `diagnostico-redes-auditoria`). Ignacio aprobó las nueve propuestas.
- **Búsqueda en cuentas de otros:** queda solo Instagram en las cuentas de los medios que ya publicaron la nota (`EN_USO` en `functions/api/compartidos.js`). Las demás nunca guardaron un posteo comprobado y cortaban por el límite de consultas; su código queda por si se reactivan.
- **Tabla «Estado del monitoreo en vivo»:** se sacó porque repetía el panel de la portada. Lo único que no estaba en otro lado, el alcance de Facebook e Instagram de 28 días, pasa a una línea en la tarjeta de seguidores. Se consulta solo a Meta al abrir Redes.
- **Historial de posteos por mes:** desde septiembre de 2026, con todas las redes (se suma TikTok).
- **Seguidores y estado:** `scripts/actualizar_redes.py` los actualiza solos cada 4 horas desde `/api/panel-vivo`. Una cuenta que no responde queda como estaba. Con más de 60 días sin publicar figura «Inactiva». La página STJ pasa a «Activa: última publicación 20/10/2026».
- **X:** queda como historial, con el estado «Sin datos desde el 23/10/2026: la conexión de X es paga».
- **WhatsApp:** se mantiene el dato, con su fecha: «seguidores cargados a mano el 21/10/2026».
- **Prueba de comentarios con Gemini:** se sacó (`functions/api/comentarios-prueba.js` y su prueba). El secreto `GEMINI_API_KEY` sigue en Cloudflare: Ignacio puede borrarlo.
- **Nombre de la página de Facebook:** 28 filas de `data/redes2.json` pasan de «JusNoticias (prensastjchubut)» a «JusNoticias», el nombre que devuelve la API. No se borró ninguna fila.
- **No cambia qué se cuenta en medios.**
- **Pruebas:** `tests/test_auditoria_redes.py` (5). Se adaptaron las que exigían la tabla sacada. 232 OK y pruebas `.mjs` OK. Probado en el navegador en 1280 y 375 px, sin errores.

## 2026-11-13 — Página de Facebook STJ: «Casi inactiva», revisado a mano (Claude, OK de Ignacio)

- **Por qué:** el relevamiento del 13/11 hecho con Claude in Chrome mostró que los dos posteos de octubre de «JusNoticias STJ» fueron solo cambios de foto de portada y de perfil. Con la regla de 60 días, el tablero la mostraba «Activa».
- **Qué:** en `data/canales.json` queda «Casi inactiva: desde el 22/04/2026 solo cambió sus fotos de portada y de perfil», con `estado_manual: true`. `scripts/actualizar_redes.py` ya no pisa un estado revisado a mano, pero sigue actualizando los seguidores.
- **Prueba:** `test_un_estado_revisado_a_mano_no_se_pisa`.

## 2026-11-13 — Visitas: la consulta a Google quedaba «Consultando…» (Claude, aviso de Ignacio)

- **Síntoma:** la pestaña Visitas no mostraba datos de Analytics ni de Search Console.
- **Causa real:** `/api/google-metrics` respondía «Error 1101: Worker threw exception» para cualquier período (consulta del 13/11 desde GitHub, rama `claude/diagnostico-google`). Cuando Google devolvía un error, el código armaba la respuesta con `rango`, una variable que no existe. Esa segunda falla rompía la función y escondía el motivo.
- **Arreglo:** `rango: range`. Ahora un error de Google llega al tablero como JSON (502) con su motivo.
- **Prueba:** `tests/test_google_metrics_error.mjs` falla con el código anterior y pasa con el arreglo. Se suma a `validar-tablero.yml`.
- **Pendiente:** con el arreglo publicado, ver qué error devuelve Google (permisos, clave o cuota) y resolverlo.


## 2026-11-13 — Visitas: reducir consultas repetidas y picos de cuota de Google

- **Qué informó Ignacio:** la sección «Visitas al sitio y presencia en buscadores» devolvió el error Resource has been exhausted (e.g. check quota).
- **Diagnóstico del código:** cada apertura solicitaba cinco informes de GA4 y tres de Search Console en paralelo. Aunque la respuesta anunciaba caché HTTP, la función no reutilizaba explícitamente una respuesta guardada en la caché de Cloudflare.
- **Cambio en rama** fix/google-metrics-quota-cache-2026-11-13:
  - Reutilizar por 15 minutos la respuesta completa para el mismo rango de fechas mediante la caché de Cloudflare.
  - Ejecutar en serie los cinco informes de Analytics y los tres de Search Console para evitar ocho solicitudes simultáneas.
  - Reintentar hasta dos veces los errores temporales de límite por minuto/servicio no disponible, con espera creciente.
  - Identificar en el error el servicio y el informe que falló.
- **Alcance:** no se cambian credenciales, permisos, datos históricos, rangos permitidos ni definiciones de métricas.
- **Prueba añadida:** una respuesta cacheada se devuelve sin volver a llamar a Google.
- **Pendiente:** ejecutar CI, revisar Cloudflare Pages y comprobar con un rango real si Google vuelve a responder. Si la cuota diaria del proyecto está agotada, solo Google puede renovarla o ampliarla desde Google Cloud Console; la caché y la secuenciación reducen consumo futuro, pero no pueden restablecer una cuota ya agotada.

## 2026-11-17 — WhatsApp: los seguidores se leen solos de la página pública del canal (Claude, pedido de Ignacio)

- **Qué:** la página pública del canal (`whatsapp.com/channel/0029VaGP0tX0lwgpiNAnBb1p`) dice «Canal • 383 seguidores». `scripts/actualizar_redes.py` la lee en cada actualización y guarda el número en `data/canales.json`. Si no responde, queda el dato anterior.
- **No hace falta API:** WhatsApp no tiene una para canales. Las vistas de cada mensaje solo las ven los administradores en la app, así que no entran.
- **Dato:** de 318 (cargado a mano el 21/10) a 383 (leído el 17/11, consulta desde GitHub, rama `claude/diagnostico-whatsapp`).
- **Pruebas:** dos en `tests/test_auditoria_redes.py` (lee «383», «1.204» y «1,2 mil»; sin dato no pisa nada).

## 2026-11-17 — WhatsApp y redes: crecimiento de seguidores y enlaces marcados para el canal (Claude, OK de Ignacio)

- **Seguidores día por día:** `data/seguidores_historial.json` guarda un valor por cuenta y por día; lo escribe `scripts/actualizar_redes.py` y nunca borra filas. Se armó hacia atrás con las versiones de `data/canales.json` guardadas en GitHub, desde el 22/10/2026. El 20 y el 21/10 se dejaron afuera porque tenían cifras redondeadas a mano.
- **Tablero:** columna «Cambio» en la tabla de seguidores de Redes (por ejemplo, WhatsApp «+65 desde el 22/10»). X muestra «—» porque no se consulta en vivo.
- **Reporte mensual:** se suma la tabla «Seguidores de nuestras cuentas», con el valor al cierre del mes y el cambio, indicando desde qué fecha se mide.
- **Enlaces para el canal:** en Visitas hay una cajita que agrega `?utm_source=whatsapp&utm_medium=canal` al enlace de una nota. `functions/api/google-metrics.js` clasifica esas visitas como «Canal de WhatsApp», y Visitas muestra el total del período.
- **Sin Chrome ni API:** las vistas y reacciones de cada mensaje no se traen (Ignacio descartó Claude in Chrome por el consumo).
- **Pruebas:** historial (un valor por día, sin borrar), columna de cambio, enlace marcado, clasificación de la fuente y seguidores en el reporte. Todas OK. Probado en el navegador en 1280 y 375 px.

## 2026-12-01 — Esquema de trabajo Claude + Codex (Claude, pedido de Ignacio)

- **Qué:** se aplica al tablero el esquema que ya usa el proyecto de trading.
  - `AGENTS.md` y `CLAUDE.md` (mismo texto) suman la etapa (congelado), los roles, el circuito de cada cambio, la regla de desacuerdos con Codex, qué necesita el «sí» de Ignacio, las excepciones autorizadas, la definición de «Listo» y la memoria compartida.
  - `BITACORA.md` tiene al principio «Trabajo en curso».
- **Codex, si tiene cupo (decisión de Ignacio, 01/12):** ya estaba conectado, pero en los PR #174, #175 y #178 contestó que no tenía cupo. Si no revisa, alcanza con las comprobaciones en verde y queda anotado.
- **Muestra de control:** `tests/muestra_control.json` y `tests/test_muestra_control.py`.
  - 10 notas reales de febrero a noviembre de 2026, con 2 publicaciones de medios cada una. Son publicaciones que el tablero ya había encontrado con «Revisión completa» y confianza alta.
  - Suma 10 notas más de temas parecidos (bancos, choques, condenas) que compiten.
  - La prueba exige que cada publicación vaya a su nota y que, si se saca su nota, no se asigne a otra.
  - El texto de las notas se bajó de JusNoticias el 01/12. El título de cada publicación sale de su dirección web.
  - No se eligieron casos de familia, menores ni delitos sexuales.
  - Comprobado que la prueba falla si se rompe el umbral de detección (se probó subiéndolo de 0,57 a 0,95).
  - No lee `data/*.json` ni la red, así que respeta la regla 3.
- **Históricos:** `REGLAS.md` (habla de Vercel y permitía escribir datos directo en `main`) y `CONTINUIDAD_IA.md` (del 20/10, apunta a otro repositorio) llevan un aviso al principio. No se borró nada. La regla de conservar las filas halladas por otro método pasó a `docs/REGLAS_IA.md`.
- **Sin cambios** en qué se cuenta, cómo se detecta ni en los datos.
- **Resultado:** PR #179. `validar`, `pruebas-historial` y Cloudflare Pages en verde; Codex revisó el commit `7508eee` y no encontró nada.

## 2026-12-01 — Notas no enviadas a medios fuera del porcentaje (Claude, pedido y «sí» de Ignacio)

- **Pedido:** las notas que no se mandan a medios no tienen que bajar el porcentaje de repercusión. Las que se mandaron y nadie levantó siguen contando como cero.
- **Por qué no se detecta solo:** las notas se mandan por el canal de WhatsApp, que no deja leer los mensajes (la página pública solo muestra nombre y seguidores). WordPress no tiene ningún dato de envío. Una etiqueta en WordPress se descartó porque queda visible en la página `/tag/…` de JusNoticias.
- **Cómo funciona:**
  - `data/no_enviadas.json` tiene la lista de entrada: 63 notas sin ningún medio cuyo tema es de servicio o agenda interna, elegidas por Claude. Son informes anuales por área, avisos de feria, resoluciones y acuerdos, cursos y jornadas, subastas y listados, y dossiers de la Biblioteca.
  - Las convocatorias de adopción quedaron adentro: algunas sí salieron en medios. Ante la duda, gana la opción más segura.
  - En la tabla de Notas, la columna «¿Se mandó a medios?» tiene un botón que pide la clave de revisión. Sirve para destildar las que sí se mandaron o marcar otras. El cambio se guarda en la base de Cloudflare (tabla `envios_medios`, `functions/api/envios.js`) y manda sobre la lista de entrada.
  - Una nota con al menos un medio nunca queda afuera.
- **Qué cambia en pantalla:**
  - El porcentaje, la portada, la oración de arriba, el resumen con filtros, el reporte mensual y la infografía se calculan sobre las notas mandadas a medios.
  - La portada sigue mostrando todas las notas publicadas y aclara cuántas quedan afuera.
- **Efecto con los datos del 01/12:** en todo el período, 321 notas publicadas y 258 mandadas. El porcentaje pasa del 67 % al 83 %. En noviembre queda 1 afuera (91 %).
- **Pruebas:** `tests/test_no_enviadas.py` ejecuta la regla con datos inventados: una marcada y sin medios queda afuera; con un medio, nunca; el botón manda sobre la lista en los dos sentidos. También prueba la validación de la API y que guardar pida la clave. Se ajustaron `test_x_manual.py` y `test_tablero_publico.py` a la carga nueva. Total: 248 OK.
- **Probado en el navegador** en 1280 y 375 px, sin errores y sin desbordes. El botón no se pudo probar guardando de verdad: necesita la base de Cloudflare y la clave.
- **Codex (PR #180):** observó que el resumen llamaba «Notas publicadas» a la cifra de las mandadas a medios. Es correcto: se cambió la etiqueta a «Notas mandadas a medios» y se sumó la prueba.
- **Resultado:** PR #180. `validar`, `pruebas-historial` y Cloudflare Pages en verde; en la segunda vuelta (commit `0e03a0d`) Codex no encontró nada. Ignacio probó guardar con el botón el 01/12 y funcionó.

## 2026-12-01 — «¿Se mandó a medios?» más claro (Claude, pedido de Ignacio)

- **Qué cambia:**
  - «✓ Se mandó» pasa a ser un botón azul relleno, y «✗ No se mandó» queda en rojo.
  - Las notas con medios muestran «✓ Se mandó» en azul, sin botón: siempre cuentan.
  - Arriba de la tabla hay una línea que explica los colores.
- **Sin cambios** en qué se cuenta.
- **Pruebas:** una nueva en `tests/test_no_enviadas.py`; todas OK. Probado en 1280 px (claro) y 375 px (oscuro), sin errores ni desbordes.

## 2026-12-01 — La clave de los botones se recuerda en cada dispositivo (Claude, pedido de Ignacio)

- **Qué:** la clave de revisión se guardaba en `sessionStorage` y se perdía al cerrar el navegador. Ahora va a `localStorage`: cada persona la pone una sola vez por computadora o celular.
- **Si se cambia la clave en Cloudflare:** la guardada da «clave incorrecta» (401), se borra y se vuelve a pedir.
- **Clave:** Ignacio pidió cambiarla. Se cambia en Cloudflare (`REVISIONES_CLAVE`); no está ni va en el repositorio.
- **Se decidió no sacarla:** el tablero es público y sin clave cualquiera podría cambiar el porcentaje.
- **Codex (PR #182):** observó que `docs/CLOUDFLARE_PAGES.md` seguía diciendo que la clave dura solo la sesión del navegador, y que en una compu compartida el siguiente usuario la hereda. Es correcto: se actualizó el paso 6 con cómo borrarla.
- **Codex (PR #182, segunda vuelta):** observó que, por estar congelado el tablero, el pedido tenía que figurar en «Excepciones autorizadas» de `AGENTS.md`. Es correcto: se agregó, junto con los colores del PR #181.
- **Pruebas:** una nueva en `tests/test_no_enviadas.py`; todas OK.

## 2026-12-01 — Clave de revisión cambiada en Cloudflare (Ignacio)

- **Qué:** Ignacio cambió el secreto `REVISIONES_CLAVE` en Cloudflare Pages (Producción) y se volvió a publicar el sitio (implementación `b04fab76`, 11:58). El valor no se anota acá: está solo en Cloudflare.
- **Prueba:** Ignacio guardó un cambio con el botón «¿Se mandó a medios?» y funcionó. Es la primera prueba de punta a punta del botón (PR #180).
- **Pendiente:** borrar `GEMINI_API_KEY` en Cloudflare, que ya no se usa.

## 2026-12-01 — Las notas de «Documentos» quedan fuera del porcentaje solas (Claude, dato de Ignacio)

- **Dato de Ignacio:** las notas de la categoría «Documentos» de WordPress no se mandaron ni se van a mandar a medios.
- **Cómo funciona:**
  - `scripts/actualizar.py` pide también las categorías de cada nota y guarda `documentos: true` en las de «Documentos» (id 417).
  - El tablero las deja fuera del porcentaje, igual que las marcadas con el botón, que puede cambiarlas.
  - Vale para las notas anteriores y las futuras, desde la próxima actualización.
- **Datos del 01/12:**
  - Hay 39 notas en «Documentos», y 32 ya estaban en `data/no_enviadas.json`.
  - Entran 2 nuevas sin medios: «Repositorio de Contenidos Institucional» (08/10) y «Juzgados Laborales de Madryn se sumaron al Octubre Rosa» (16/10).
  - Otras 5 tienen medios y siguen contando (regla 9: toda difusión cuenta). Son el Informe Anual de la OM-OVG, el Informe Anual de la Presidencia, la ley de la Cámara, la diplomatura en criminología y la despedida en los ETIs de Trelew.
- **Pruebas:** dos nuevas en `tests/test_no_enviadas.py`, una para la regla del tablero con «Documentos» y otra para la marca en `actualizar.py`. Todas OK.

## 2026-12-02 — Lo que excluyó el verificador no vuelve a contar (Claude, «sí» de Ignacio)

- **Falla:**
  - `scripts/verificar_publicaciones.py` lee cada candidata y, si no es la misma nota, la deja en «Baja» con «Excluida del conteo».
  - En la corrida siguiente, el recolector vuelve a encontrar el mismo enlace como coincidencia por tema o por título, con confianza «Media».
  - Al juntar las dos filas (`_fusionar`, en `scripts/historial.py`), quedaba la confianza «Media» de la fila nueva, y la publicación volvía a contar.
  - El verificador no la vuelve a leer porque ya figura como revisada.
- **Efecto con los datos del 02/12:** 203 publicaciones excluidas contaban. Ejemplos: Sitio Andino sobre Alperovich y un artículo sobre el Día del Geólogo asignado a un curso.
- **Arreglo:**
  - `respetar_exclusion` deja en «Baja» toda fila con «Excluida del conteo», salvo que tenga una confirmación real: verificación de texto, revisión manual o confirmación con el botón.
  - Se aplica al juntar filas y, en `scripts/actualizar.py`, a todas antes de las revisiones manuales.
  - No se borra ninguna fila.
- **Cifras simuladas sobre los datos del 02/12:**

  | | Antes | Ahora |
  |---|---|---|
  | Todo el período | 88 % | 84 % |
  | Noviembre | 94 % | 91 % |
  | Publicaciones | 1.553 | 1.351 |
  | Medios | 207 | 189 |

  Se ve en el tablero después de la primera actualización automática, que dispara el mismo cambio de `actualizar.py`.
- **Para revisar:**
  - Unas 40 de las 203 repiten en la dirección web el título de la nota y pueden ser buenas. Por ejemplo, El Comodorense sobre Mariel Suárez y Comodoro 24 sobre el fallo Peugeot.
  - Se recuperan con `data/revision_manual.json` («confirmar»), porque el detalle de la nota no muestra las excluidas.
  - No se confirmaron a ojo.
- **Pruebas:**
  - `tests/test_respetar_exclusiones.py`, con filas inventadas: una coincidencia más débil no revive una exclusión; las filas ya guardadas se corrigen sin borrarse; una confirmación real manda; el orden en `actualizar.py` es el correcto.
  - Falla sin el arreglo y pasa con él. Todas OK.
- **Errores ya cometidos:** se sumó la fila 12 a `docs/REGLAS_IA.md`.
- **Codex:** no revisó este PR (#186) porque contestó que no tenía cupo («usage limits»). Según `AGENTS.md`, se une con las comprobaciones en verde.

## 2026-12-03 — «Mismo caso con redacción propia» cuenta como confirmación (Claude, observación de GPT en el PR #186)

- **Observación de GPT:**
  - Como Codex no tenía cupo, GPT hizo una revisión de respaldo del PR #186.
  - Señaló que `respetar_exclusion` no reconocía como confirmación «Revisión completa (mismo caso con redacción propia)» ni su variante «…hallado por buscador».
  - Esos métodos también se confirman leyendo el texto (`evidencia_misma_nota`, en `scripts/actualizar.py`).
- **Arreglo:** se agregan a `CONFIRMACIONES` en `scripts/historial.py`.
- **Efecto hoy:** ninguno. Ninguna fila combina hoy esos métodos con «Excluida del conteo».
- **Lo que no se cambió:**
  - GPT también planteó «Revisión completa (solo títulos)» y «Revisión completa» a secas. Son coincidencias por título, más débiles que la lectura del texto que hace el verificador, así que la exclusión sigue mandando.
  - Hay una prueba que lo fija.
  - Si Ignacio decide otra cosa, se cambia (regla 5).
- **Pruebas:**
  - En `tests/test_respetar_exclusiones.py` se suman los dos métodos de «mismo caso» y el caso de solo título.
  - La de «mismo caso» falla sin el arreglo y pasa con él.
- **Codex:** no revisó el PR #187 porque contestó que no tenía cupo («usage limits»). Se une con las comprobaciones en verde. La observación que lo originó vino de la revisión de respaldo de GPT en el PR #186.

## 2026-12-03 — Regla para el cupo de Codex (Claude, decisión de Ignacio)

- **Dato:** el panel de uso de Codex muestra el plan gratis de ChatGPT, con un límite mensual al 0 %, que se renueva en 22 días (alrededor del 25/12). Por eso fallaron las revisiones de los PR #186 y #187.
- **Decisión de Ignacio:** esperar (opción 1), sin plan pago ni revisor con la API.
- **Regla nueva en `AGENTS.md` y `CLAUDE.md`, sección «Cupo de Codex»:**
  - Sin cupo, se une con las pruebas en verde.
  - Los cambios en qué se cuenta esperan una revisión de respaldo de GPT en el PR.
  - Con cupo, Codex queda «solo cuando se pide», y `@codex review` se escribe únicamente en los PR que cambian código.

