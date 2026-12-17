# APIs, CLIs y bots

Para un desarrollador solo, la experiencia de desarrollador se reduce a **contratos fijos y cero sorpresas**: errores en formato estándar, paginación por cursor desde el primer día, fechas RFC 3339 e idempotencia en lo que cuesta caro repetir. Sin `Idempotency-Key`, un reintento sobre un endpoint que publica o renderiza puede hacerlo dos veces (inferencia).

## Estado de las normas (diciembre de 2026)

| Norma | Estado |
|---|---|
| RFC 9457 | Vigente desde julio de 2023; reemplazó a la RFC 7807 ([RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html)) |
| OpenAPI 3.2 | Publicada en septiembre de 2025; compatible con 3.1. Añade streaming con `itemSchema`, tags jerárquicos, método `QUERY`, `additionalOperations`, Device Authorization Flow ([OpenAPI 3.2](https://spec.openapis.org/oas/v3.2)) |
| Cabeceras `RateLimit` / `RateLimit-Policy` | Borrador IETF -12 (20-nov-2026), no es RFC ([draft](https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/)) |
| `Idempotency-Key` | Borrador IETF -09 (21-nov-2026, expira 25-may-2027); la clave es única y no se reutiliza con otro payload ([draft -09](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header-09)) |

## Reglas comprobables

| # | Regla | Umbral | Fuente |
|---|---|---|---|
| 1 | Errores | `application/problem+json` con `type`, `title`, `status`, `detail` e `instance`; nunca stack traces | [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html); [Zalando #176 y #177](https://opensource.zalando.com/restful-api-guidelines/) |
| 2 | Paginación | `page_size` y `page_token` opacos **desde el día 1** (agregarla después rompe compatibilidad) | [AIP-158](https://google.aip.dev/158) |
| 3 | Fechas | RFC 3339 en UTC, con `T` y `Z` en mayúscula | [Zalando #169](https://opensource.zalando.com/restful-api-guidelines/) |
| 4 | POST que publican o renderizan | Con `Idempotency-Key` | [Borrador IETF -09](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header-09) |
| 5 | Trabajos largos | `202` + URL de estado + `Retry-After`; `429` con `Retry-After` | [Azure Guidelines](https://raw.githubusercontent.com/microsoft/api-guidelines/vNext/azure/Guidelines.md) |
| 6 | Nombres | Un solo estilo (snake_case encaja con Python) | Zalando #118 |
| 7 | Compatibilidad | No romper. Si no hay remedio, versión por fecha en la consulta (`api-version=AAAA-MM-DD`), nunca en la ruta | Zalando #106, #115; Azure |
| 8 | Contrato | Un solo archivo OpenAPI 3.1 o 3.2 | [OpenAPI 3.2](https://spec.openapis.org/oas/v3.2) |
| 9 | Ayuda del CLI | `-h` y `--help`, con ejemplos primero | [clig.dev](https://clig.dev/) |
| 10 | Salidas del CLI | Datos a stdout; logs y errores a stderr; `--json`; código 0 si salió bien, distinto de 0 si falló | clig.dev |
| 11 | Color en el CLI | Apagado si no hay TTY, si existe `NO_COLOR`, si `TERM=dumb` o con `--no-color` | clig.dev |
| 12 | Respuesta del CLI | Mostrar algo en **< 100 ms**; progreso visible; sin animaciones fuera de TTY (tareas programadas) | clig.dev |
| 13 | Acciones peligrosas | `--dry-run` y `--force`; los secretos nunca van en flags ni en variables de entorno | clig.dev |
| 14 | Embeds de Discord | Título 256; descripción 4096; hasta 25 campos (nombre 256, valor 1024); pie 2048; autor 256; suma total ≤ 6000; hasta 10 embeds por mensaje; color como entero. **Truncar antes de enviar** | [Discord Docs](https://docs.discord.com/developers/resources/message) |
| 15 | Documentación | Tutorial, guías de tarea, referencia y explicación, separados | [Diátaxis](https://diataxis.fr/start-here/) |

## Errores (RFC 9457)

- `type`: URI del tipo de problema (por defecto `about:blank`). `status`: informativo, igual al código HTTP real. `title`: resumen estable del tipo. `detail`: esta ocurrencia, para corregir (el cliente no lo parsea). `instance`: URI de la ocurrencia.
- Extensiones permitidas (p. ej. `errors[]` de validación); el cliente ignora las que no conoce.
- Con varios problemas, reportar el más relevante.

## Paginación (AIP-158)

- Request: `page_size`, `page_token`. Response: `next_page_token`, `total_size` opcional (puede ser estimado).
- `page_size` ausente o 0 → valor por defecto documentado; mayor que el máximo → se reduce; negativo → `INVALID_ARGUMENT`.
- Tokens opacos y URL-safe (base64 de algo legible no basta), no otorgan autorización, pueden expirar (regla: 3 días). `next_page_token` vacío solo al final.
- Azure usa `value` + `nextLink` absoluto (omitido en la última página, nunca null).

## Más reglas útiles

- **Zalando:** rutas en kebab-case (#129), query en snake_case (#130), recursos en plural (#134), URLs sin verbos (#141), enums en UPPER_SNAKE_CASE (#240), fechas con sufijo `_at` (#235), preferir cursor a offset (#160), evitar conteo total (#254), un único YAML OpenAPI (#101).
- **Azure:** operaciones largas si el p99 > 1 s; monitores retenidos ≥ 24 h; códigos: POST que crea → 201, acción → 200, DELETE → 204 aunque no exista; no devolver secretos en GET; unidades en el nombre (`ttlSeconds`).
- **API local de herramienta personal (práctica común):** escuchar solo en 127.0.0.1, token en cabecera para endpoints que cambian estado, CORS cerrado, sin secretos ni stack traces en la respuesta.

## CLI (clig.dev)

- [ ] `app`, `app -h`, `app --help` muestran ayuda con **ejemplos primero**; enlace a documentación.
- [ ] Salida humana si hay TTY; `--json` para máquinas; `--plain` una línea por registro; `-q` silencioso.
- [ ] Decir qué cambió y sugerir el siguiente comando.
- [ ] Color: decidir por separado para stdout y stderr (TTY), apagar con `NO_COLOR` no vacía, `TERM=dumb` o `--no-color`; respetar `FORCE_COLOR`; rojo solo para errores.
- [ ] Errores esperados reescritos en lenguaje claro con la corrección; lo más importante al final; errores inesperados con traza a archivo y cómo reportar.
- [ ] Prompts solo si stdin es TTY; `--no-input`; todo valor también por flag; Ctrl-C siempre funciona.
- [ ] Confirmación según gravedad: leve opcional; moderada con prompt y `--dry-run`; severa tecleando el nombre del recurso.
- [ ] Nombres de flags estándar: `-a/--all`, `-d/--debug`, `-f/--force`, `-n/--dry-run`, `-o/--output`, `-q/--quiet`, `--json`, `--version`.
- [ ] Secretos por archivo, stdin o gestor de secretos; nunca por flag ni variable de entorno.
- [ ] Precedencia: flags > entorno > config de proyecto > usuario > sistema.
- [ ] Barras de progreso a stderr, apagadas sin TTY (tareas programadas, .exe sin consola).
- Python: `sys.stdout.isatty()` + `os.environ.get("NO_COLOR")`. En Windows, `sys.stdout.reconfigure(errors="replace")` evita caídas por caracteres fuera de cp1252. `scripts/color.py` sigue estas reglas y sirve de ejemplo.

## Bots de Discord

- Contenido de mensaje: hasta **2000** caracteres.
- Embed: título 256, descripción 4096, 25 campos (256/1024), pie 2048, autor 256, suma de todos los embeds ≤ **6000**, hasta 10 embeds.
- El `color` del embed es un **entero** (`int("2A62A8", 16)` = 2777768; `color.py convertir` lo da). La barra es delgada: el color **categoriza**, no lleva texto; la legibilidad la da el tema de Discord. Una franja de estado debe tener ≥ 3:1 contra el fondo del tema (oscuro: #313338) si comunica algo.
- Components V2 (bandera `1 << 15`): el mensaje solo puede llevar `components`; `content` o `embeds` dan error 400 y la bandera no se quita.
- [ ] Truncar cada campo antes de enviar; nunca depender del color solo (emoji o texto de estado).

## Ejemplos resueltos

### 1. «Ferretería El Tornillo»: el embed de pedido urgente

**Antes:** `embed.color = 0x5B3A8C` (morado) para «urgente», sin texto que lo diga, y una descripción de 5,200 caracteres con el detalle del pedido.

**Qué falla:** la franja contra el tema oscuro (`#313338`) da **1.46:1**: no llega al 3:1 de un elemento que comunica algo, y el estado va solo en el color. Discord rechaza la descripción porque pasa de 4096.

**Después:** `embed.color = 15774258` (`0xF0B232`, lo da `color.py convertir`), título «⚠ Urgente: pedido 1042» y la descripción truncada antes de enviar:

```python
def truncar(texto, limite):
    return texto if len(texto) <= limite else texto[: limite - 1] + "…"
embed.description = truncar(detalle, 4096)
```

**Medido:** franja `#F0B232` contra `#313338`, **6.69:1** (Lc −61.0); descripción de 4,096 caracteres; el estado se lee sin color.

### 2. CLI «semillero»: errores en rojo

**Antes:** `print("\x1b[38;2;204;0;0mError: no existe el archivo\x1b[0m")`, siempre, a stdout.

**Qué falla:** rojo `#CC0000` sobre el fondo `#0C0C0C` de Windows Terminal da **3.32:1** (Lc −25.0). Los códigos de escape ensucian los logs cuando no hay TTY, no respeta `NO_COLOR` y el error va a stdout.

**Después:**

```python
import os, sys
color = sys.stderr.isatty() and not os.environ.get("NO_COLOR") and os.environ.get("TERM") != "dumb"
rojo, fin = ("\x1b[1;91m", "\x1b[0m") if color else ("", "")
print(f"{rojo}✕ Error:{fin} no encontré pedidos.csv. Prueba: semillero importar --archivo RUTA", file=sys.stderr)
sys.exit(1)
```

El rojo es el de la paleta del usuario (91, rojo brillante) y solo marca el prefijo; el mensaje va en el color normal del texto.

**Medido** (esquema Campbell de [Windows Terminal](https://learn.microsoft.com/en-us/windows/terminal/customize-settings/color-schemes)): prefijo `#E74856` sobre `#0C0C0C`, **5.09:1** pero **Lc −36.7** (pasa WCAG y no llega a 60 en APCA: por eso el rojo solo marca el prefijo, con ✕); mensaje `#CCCCCC` sobre `#0C0C0C`, **12.18:1** (Lc −75.5). Sin TTY: 0 códigos de escape; código de salida 1.
