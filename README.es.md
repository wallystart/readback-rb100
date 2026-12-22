# Readback (RB-100)

[English](README.md)

**Un lenguaje controlado para personas y agentes de IA.**
Un término, un significado. Una oración, una instrucción. Cada respuesta repite la tarea antes de empezar.

```text
Antes:   Validá los mappings curados as needed y manejá las colisiones correctamente.
Después: Verifica cada valor de origen contra la tabla de referencia.
         Si un valor de origen tiene 2 o más valores destino, informa el valor de origen. Detén la tarea.
```

## Por qué

En aviación, el piloto repite cada instrucción del control aéreo. Una palabra mal entendida
puede causar un accidente. Por eso la aviación usa un lenguaje controlado.

En IA pasa lo mismo. Escribes una instrucción y un modelo la interpreta. Si una palabra tiene
dos significados, el modelo elige uno. El error aparece recién cuando la salida está mal.

Readback pasa el trabajo de interpretar del modelo al texto. El objetivo: que cada oración tenga una sola lectura,
y que cada hueco del texto sea una pregunta explícita, no una suposición en silencio.

## Español, inglés y código

- El código va siempre en inglés: identificadores, tablas, columnas, comentarios, códigos de estado.
- La prosa usa un solo idioma por texto. No mezcles idiomas en una oración.
- Los identificadores van entre backticks y no se traducen: "la tabla `orders`".
- Los préstamos del inglés ("el pipeline", "el commit") se usan solo si están en [`lang/es/loanwords.md`](lang/es/loanwords.md).
- Un prompt indica su idioma en la primera línea:

```text
Idioma: es. Idioma de respuesta: es. Código: en.
```

## Úsalo

| Dónde | Qué hacer |
|---|---|
| Cualquier chat (Claude, ChatGPT, Gemini, Copilot Chat) | Pega [`lang/es/readback.es.md`](lang/es/readback.es.md) en las instrucciones del proyecto o al inicio del chat. |
| Repos con agentes (Codex, Copilot, Cursor, Claude Code) | Copia `readback.md` y `lang/es/` al repo. Pega [`adapters/AGENTS.snippet.md`](adapters/AGENTS.snippet.md) en tu `AGENTS.md` y cambia `Prose language` a `es`. |
| Herramientas con Agent Skills | Copia [`skills/readback/`](skills/readback/) a la carpeta de skills. El skill incluye el paquete de español. |
| Vale (opcional) | Copia [`tools/vale/`](tools/vale/). El estilo `ReadbackES` revisa los archivos `*.es.md`. |

## Archivos del paquete de español

| Archivo | Contenido |
|---|---|
| [`readback.es.md`](lang/es/readback.es.md) | Las reglas básicas en español. |
| [`verbs.md`](lang/es/verbs.md) | Verbos aprobados, con un solo significado cada uno. |
| [`avoid.md`](lang/es/avoid.md) | Palabras a evitar, con su reemplazo. |
| [`loanwords.md`](lang/es/loanwords.md) | Préstamos aceptados y palabras que se traducen. |
| [`rules.md`](lang/es/rules.md) | Reglas propias del español: imperativo, sujeto explícito, gerundios, verbos modales. |

## ¿Funciona?

Hicimos tres pruebas chicas, cada lectura en una sesión nueva. Detalles: [`tests/`](tests/).

- **Prompt vago contra prompt Readback.** Con el vago, 3 lecturas entendieron 3 tareas distintas. Con Readback, las 3 coincidieron.
- **Misma información, estilo libre contra Readback.** La mayor parte de la mejora viene de la información que las reglas
  obligan a escribir. El estilo igual cambió el flujo de control: las paradas en medio de un párrafo llegaron al código en
  0 de 3 lecturas; en pasos numerados, en 3 de 3.
- **El skill (v0.3).** Un revisor independiente comparó cada reescritura con su original: no se perdió ningún requisito
  y no se inventó ningún valor. En textos que ya estaban bien escritos, la revisión encontró de 2 a 5 huecos reales.

## Qué no hace

- No verifica si el contenido es correcto, solo si el texto se lee de una sola manera. Una spec de datos sigue necesitando
  una revisión de alguien que conozca los datos.
- En un texto que ya es claro, encuentra menos. Es lo esperable.
- Puede hacer preguntas que al autor le parecen obvias. El skill descarta un hallazgo si no puede nombrar dos lecturas
  distintas, pero algunas quedan.

La especificación completa está en inglés: [`SPEC.md`](SPEC.md). Si este texto y el texto en inglés
son distintos, vale el inglés.

---

Escrito en Readback (RB-100, v0.3), perfil: docs.
