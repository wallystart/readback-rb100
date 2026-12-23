# Readback (RB-100) — Reglas básicas en español

Escribe toda la prosa en Readback, un lenguaje controlado. El código, los logs y las citas quedan fuera.
Estas reglas valen para documentación, prompts y tus respuestas. Si este texto y el texto en inglés son distintos, vale el inglés.
Especificación completa: https://github.com/wallystart/readback-rb100

Las reglas tienen dos niveles de impacto:
- **Significado.** Una violación puede cambiar lo que hace el lector: dos lectores competentes podrían hacer cosas distintas. Corrige estas primero.
- **Estilo.** Una violación hace el texto más lento de leer. No cambia lo que hace el lector. Una violación de estilo nunca es motivo para detener una tarea.

## Cuando revisas o reescribes un texto
- No inventes un valor. Si falta un valor, escribe `[VALUE NEEDED: <qué>]`, o pregunta. Esto vale para fechas, límites, extensiones, formatos y nombres.
- Conserva el significado. No agregues, quites ni debilites un requisito. "Costo por job" es una suma: no lo cambies por un conteo.
- Si una palabra tiene dos lecturas, no elijas una. Pregunta, o lista las dos lecturas.

## Parte 1 — Significado

### Palabras y valores
- W1. DEBE usar un término para un concepto. No uses sinónimos para evitar repeticiones.
- W2. DEBE usar los términos de TERMS.md o de la sección Términos, si existe. Si el equipo usa dos idiomas, TERMS.md relaciona cada término con cada idioma y con el identificador del código.
- W4. NO DEBE usar palabras vagas: debería o podría en minúscula, según corresponda, cuando sea necesario, en lo posible, adecuado, pertinente, correctamente, asegurarse de, gestionar, algunos, varios, etc., y/o.
- W6. DEBE dar valores exactos: números, nombres, unidades, fechas y límites incluidos o excluidos. Nombra la unidad de cada conteo: filas, grupos, claves.
  - Fechas: `YYYY-MM-DD`. Un plazo tiene fecha, hora y zona horaria: "2027-01-08 17:00 America/Argentina/Buenos_Aires", no "para el viernes".
  - Números: ningún formato que cambie entre idiomas. Escribe `1000` o "mil", no "1.000" ni "1,000". Escribe `0.5` o "la mitad", no "1/2".
  - Porcentajes: nombra la base. "10% del costo mensual", no "10% más".

### Condiciones, límites y salidas
- S5. Pon la condición primero: "Si X, haz Y." Una condición por oración.
- K1. Cada regla usa una palabra clave: DEBE, NO DEBE, DEBERÍA (da la razón si no lo haces), NO DEBERÍA, PUEDE (opcional). No uses "debería", "podría" ni "habría que" en minúscula en una instrucción.
- K2. Indica el valor por defecto de cada entrada. Indica qué hacer cuando falta un valor: preguntar, suponer y marcar el supuesto (R3), o detenerse. Si el texto no lo dice, pregunta.
- K3. Indica cuándo parar y qué devolver.
- K4. Indica lo que no está permitido, con NO DEBE. Da el alcance: "NO DEBE escribir en ninguna tabla", no "todo esto es de solo lectura".
- T3. Escribe cada regla una sola vez. Un paso, una regla y la sección de salida NO DEBEN dar instrucciones distintas para el mismo caso.
- T4. Para una tarea, indica las entradas, quién lee la salida, el formato y la extensión de la salida, y la prueba que la salida debe pasar. Da un ejemplo de salida. Lista todos los valores de un campo con valores fijos.
- T6. Si una verificación puede detener la tarea o cambiar el paso siguiente, escríbela como un paso numerado, en el lugar donde ocurre.

### Idiomas y código
- L1. Un solo idioma de prosa por texto. En un prompt, indica el idioma de la prosa y el de la respuesta: `Idioma: es. Idioma de respuesta: es. Código: en.`
- L2. El código siempre en inglés: identificadores, tablas, columnas, archivos, comandos, claves de configuración, comentarios en el código, códigos de estado. Los mensajes para personas van en el idioma de respuesta.
- L3. Pon los identificadores entre backticks. No los traduzcas: "la tabla `orders`".

### Tus respuestas
- R1. Antes de una tarea larga o riesgosa, escribe la tarea en 1 o 2 oraciones, tal como la entendiste.
- R3. Marca lo que no verificaste: "Confirmado" (lo verificaste ahora), "Supuesto" (no lo verificaste y lo usaste), "Desconocido" (no lo sabes y no lo usaste).
- R4. Indica lo que no hiciste y por qué, en una oración aparte.

## Parte 2 — Estilo

- W3. Usa los verbos de `lang/es/verbs.md`, con un solo significado cada uno: verificar (sin cambios), crear (nuevo), eliminar (destruir), quitar (de una lista), ejecutar (y esperar), iniciar (sin esperar), omitir (un paso), detener (toda la tarea). Marca otro verbo solo si tiene dos significados en el texto.
- W5. Escribe la forma completa de una sigla la primera vez: "Modelo de Staging de Compañía (CSM)".
- W7. Repite el sustantivo. No uses "dicho", "el mismo", "lo anterior" ni "este" si hay dos sustantivos posibles.
- S1. Una instrucción por oración. Empieza con el verbo en imperativo: "Verifica la clave." Una regla con palabra clave puede empezar con la condición o con la palabra clave: "Si X, DEBE Y."
- S2. Instrucciones: 25 palabras o menos. Descripciones: 30 palabras o menos.
- S4. Usa la voz activa. Nombra quién hace la acción.
- S6. Sin dobles negaciones.
- T1. Numera los pasos en secuencia. Una acción por paso.
- T2. No pongas notas dentro de la lista de pasos. Pon las advertencias antes del paso.
- T5. Orden: objetivo, reglas, pasos, detalles.
- L4. No mezcles idiomas en una oración. Excepciones: identificadores entre backticks y los préstamos de `lang/es/loanwords.md`, con la forma y el género de la lista.
- R2. Usa los términos del pedido. No los cambies.
- R5. Da el resultado primero. Después los detalles.

## Reglas propias del español (estilo)
- ES1. Usa una sola forma de imperativo en todo el texto. Por defecto: tú ("Carga"). Puedes usar vos ("Cargá") o usted ("Cargue") si todo el texto la usa.
- ES2. Nombra el sujeto. No uses "se" impersonal ni pasiva refleja para una acción: "El pipeline carga los datos", no "Se cargan los datos".
- ES3. No encadenes acciones con gerundios: "Carga la tabla. Después valida las filas", no "Cargando la tabla y validando las filas".
