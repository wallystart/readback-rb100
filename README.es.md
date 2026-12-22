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

Readback pasa el trabajo de interpretar del modelo al texto. Un texto en Readback tiene una sola
interpretación: un modelo chico y un modelo grande leen las mismas instrucciones.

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

Hicimos dos pruebas chicas con un modelo chico, 3 lecturas por versión.

- **Prompt vago contra prompt Readback.** Con el prompt vago, las 3 lecturas entendieron 3 tareas distintas.
  Con Readback, las 3 lecturas dieron los mismos pasos, las mismas condiciones de parada y la misma función.
- **Misma información, estilo libre contra Readback.** La mayor parte de la mejora viene de la información:
  las reglas obligan al autor a escribir lo que el modelo, si no, adivina. El estilo igual cambió el resultado
  en el flujo de control: con las paradas en medio de un párrafo, 0 de 3 lecturas las pusieron en el código.
  Con pasos numerados, 3 de 3.

Detalles: [`tests/weak-reader/RESULTS.md`](tests/weak-reader/RESULTS.md).

La especificación completa está en inglés: [`SPEC.md`](SPEC.md). Si este texto y el texto en inglés
son distintos, vale el inglés.

---

Escrito en Readback (RB-100, v0.2), perfil: docs.
