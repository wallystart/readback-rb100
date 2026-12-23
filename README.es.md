# Readback (RB-100)

[English](README.md)

**Un lenguaje controlado para personas y agentes de IA.**
Un término, un significado. Una oración, una instrucción. Antes de una tarea larga o riesgosa, la respuesta repite la tarea.

```text
Antes:           Validá los mappings curados as needed y manejá las colisiones correctamente.
El skill pide:   ¿Qué es una colisión? ¿Qué hacés cuando encontrás una?
Después:         Verifica cada valor de origen contra la tabla de referencia.
                 Si un valor de origen tiene 2 o más valores destino, informa el valor de origen. Detén la tarea.
```

En `review` y `rewrite`, el skill no inventa valores. Los pregunta, o los marca con `[VALUE NEEDED]`. El autor escribió las respuestas.
En `write`, el skill puede elegir un valor, y marca sus elecciones principales como supuestos. En una auditoría, no marcó 1 elección.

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
| Vale (opcional) | Copia `tools/vale/.vale.ini` y la carpeta `tools/vale/styles/` a la raíz de tu repo, juntos. El estilo `ReadbackES` revisa los archivos `*.es.md`. Vale solo revisa listas de palabras: no reemplaza al skill. |

## Archivos del paquete de español

| Archivo | Contenido |
|---|---|
| [`readback.es.md`](lang/es/readback.es.md) | Las reglas básicas en español. |
| [`verbs.md`](lang/es/verbs.md) | Verbos aprobados, con un solo significado cada uno. |
| [`avoid.md`](lang/es/avoid.md) | Palabras a evitar, con su reemplazo. |
| [`loanwords.md`](lang/es/loanwords.md) | Préstamos aceptados y palabras que se traducen. |
| [`rules.md`](lang/es/rules.md) | Reglas propias del español: imperativo, sujeto explícito, gerundios, verbos modales. |

## ¿Funciona?

Hicimos cinco pruebas chicas, todas con modelos de Claude: Haiku, Sonnet y Opus. Cada ejecución fue en una sesión nueva.
El método, los prompts y los resultados están en [`tests/`](tests/). El repo no publica las salidas completas de las pruebas.

1. **Prompt vago contra prompt Readback.** Haiku leyó cada prompt 3 veces. Con el vago, las 3 ejecuciones entendieron 3 tareas distintas.
   Con Readback, las 3 dieron los mismos pasos y las mismas paradas. La firma de la función varió en 1 de 3 ejecuciones.
   La versión siguiente del prompt lo corrigió.
2. **Misma información, estilo libre contra Readback.** Haiku, 3 ejecuciones por versión. La mayor parte de la mejora viene de la
   información que las reglas obligan a escribir. El estilo igual cambió el flujo de control. Las paradas en medio de un párrafo
   llegaron al código en 0 de 3 ejecuciones. En pasos numerados, en 3 de 3.
3. **El skill.** Sonnet ejecutó el skill. Claude Opus comparó 1 de las 3 reescrituras, una spec de datos, con su original.
   La versión final no perdió requisitos ni inventó valores. La primera agregó 1 requisito, y corregimos el skill.
   En 2 textos claros, la primera revisión dio 8 y 4 hallazgos de significado, con ruido. Ajustamos el skill con esos
   mismos textos, y después dio 5 y 2.
4. **Dos auditorías de otra sesión de Claude Code que inició el autor.** No es un tercero independiente.
   Cada auditoría escribió 4 textos nuevos y probó el skill con ellos.
   - Primera auditoría (v0.3): la reescritura de una spec no perdió ninguno de 18 requisitos. En un runbook claro, según el
     auditor, 3 de 5 hallazgos eran huecos reales y 2 eran ruido. En un prompt vago, la reescritura evitó que Haiku inventara
     un umbral en 3 de 3 ejecuciones. Esa reescritura debilitó 3 de 15 requisitos, cambió 1 y agregó 1. El skill listó los 3
     debilitados como preguntas abiertas, no como debilitados.
   - Segunda auditoría (v0.3.1): en un runbook claro, 1 de 3 hallazgos era ruido. Otra ejecución sobre el mismo texto dio 6
     hallazgos, y 3 eran ruido. En un prompt vago, la reescritura debilitó 1 de 16 requisitos. Una spec tenía un caso sin
     definir que el skill no encontró.

5. **Borrador v0.4.** El modo `terms` encontró los 4 grupos de sinónimos plantados en un repo de ejemplo de 5 archivos. En 3 repos reales, uno de ellos este repo, encontró 34 grupos: 15 reales, 14 menores y 5 de ruido. 127 de 130 ubicaciones citadas apuntaban al término. En un repo privado (177 archivos), encontró 14 grupos: 7 reales, 6 dudosos y 1 de ruido. Las
   reglas de fechas y números marcaron cada caso plantado (`para el viernes`, `1/2`, `1.000`, un porcentaje sin base) en 4 de 4
   ejecuciones. Una auditoría de la v0.4 corrió una revisión 5 veces: dio de 5 a 7 hallazgos de significado, y 4 hallazgos aparecieron
   en menos de 3 de las 5 ejecuciones.

Las pruebas son chicas y usan una sola familia de modelos. Los problemas abiertos están en [`tests/`](tests/).

## Qué no hace

- No compara el contenido con los hechos. Verifica si el texto tiene una sola lectura.
  Una spec de datos sigue necesitando la revisión de alguien que conozca los datos.
- En un texto que ya es claro, encuentra menos. Es lo esperable.
- Puede marcar ruido. En las auditorías, de 1 a 3 hallazgos de significado en un texto claro eran ruido.
- Los resultados cambian entre ejecuciones. Dos ejecuciones sobre el mismo texto dieron 3 y 6 hallazgos.
- Puede no ver un caso que el texto no define.
- Una reescritura puede debilitar un requisito sin informarlo. Lee la verificación de preservación y compara la reescritura con tu original.

La especificación completa está en inglés: [`SPEC.md`](SPEC.md). Si este texto y el texto en inglés
son distintos, vale el inglés.

---

Escrito en Readback (RB-100, v0.4), perfil: docs.
