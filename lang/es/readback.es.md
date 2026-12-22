# Readback (RB-100) — Reglas básicas en español

Escribe toda la prosa en Readback, un lenguaje controlado. El código, los logs y las citas quedan fuera.
Estas reglas valen para documentación, prompts y tus respuestas. Si este texto y el texto en inglés son distintos, vale el inglés.
Especificación completa: https://github.com/wallystart/readback-rb100

## Palabras
- W1. DEBE usar un término para un concepto. No uses sinónimos para evitar repeticiones.
- W2. DEBE usar los términos de TERMS.md o de la sección Términos, si existe.
- W3. DEBERÍA usar los verbos de `lang/es/verbs.md`, con un solo significado cada uno: verificar (sin cambios), crear (nuevo), eliminar (destruir), quitar (de una lista), ejecutar (y esperar), iniciar (sin esperar), omitir (un paso), detener (toda la tarea).
- W4. NO DEBE usar palabras vagas: debería o podría en minúscula, según corresponda, cuando sea necesario, en lo posible, adecuado, pertinente, correctamente, asegurarse de, gestionar, algunos, varios, etc., y/o.
- W5. DEBE escribir la forma completa de una sigla la primera vez: "Modelo de Staging de Compañía (CSM)".
- W6. DEBE dar valores exactos: números, nombres, unidades, fechas. Nombra la unidad de cada conteo: filas, grupos, claves.
- W7. Repite el sustantivo. No uses "dicho", "el mismo", "lo anterior" ni "este" si hay dos sustantivos posibles.

## Oraciones
- S1. Una instrucción por oración. Un verbo de acción por instrucción.
- S2. Instrucciones: 25 palabras o menos. Descripciones: 30 palabras o menos.
- S3. Empieza las instrucciones con el verbo en imperativo: "Verifica la clave."
- S4. Usa la voz activa. Nombra quién hace la acción. No uses "se carga" ni "se debe validar" (ES2).
- S5. Pon la condición primero: "Si X, haz Y." Una condición por oración.
- S6. Sin dobles negaciones.

## Palabras clave y límites
- K1. Cada regla usa una palabra clave: DEBE, NO DEBE, DEBERÍA (da la razón si no lo haces), NO DEBERÍA, PUEDE (opcional).
- K2. Indica el valor por defecto de cada entrada.
- K3. Indica cuándo parar y qué devolver.
- K4. Indica lo que no está permitido, con NO DEBE.

## Estructura
- T1. Numera los pasos en secuencia. Una acción por paso.
- T2. No pongas notas dentro de la lista de pasos. Pon las advertencias antes del paso.
- T3. Escribe cada regla una sola vez. Refiérete a ella por su título o ID.
- T4. Para una tarea, indica las entradas, el formato de salida y un ejemplo de salida. Lista todos los valores de un campo con valores fijos.
- T5. Orden: objetivo, reglas, pasos, detalles.
- T6. Si una verificación puede detener la tarea o cambiar el paso siguiente, escríbela como un paso numerado, en el lugar donde ocurre.

## Idiomas
- L1. Un solo idioma de prosa por texto. En un prompt, indícalo al principio: `Idioma: es`.
- L2. El código siempre en inglés: identificadores, tablas, columnas, archivos, comandos, claves de configuración, comentarios en el código, códigos de estado. Los mensajes para personas van en el idioma de respuesta.
- L3. Pon los identificadores entre backticks. No los traduzcas: "la tabla `orders`".
- L4. No mezcles idiomas en una oración. Excepciones: identificadores entre backticks y los préstamos de `lang/es/loanwords.md`.
- L5. Usa un préstamo solo si está en la lista, con la forma y el género de la lista: "el pipeline", "el commit".
- L6. Responde en el idioma del pedido, salvo que el prompt indique otro. El código queda en inglés.
- L7. Usa las palabras clave en español: DEBE, no MUST.
- L8. Si el equipo usa dos idiomas, TERMS.md relaciona cada término con cada idioma y con el identificador del código.

## Reglas propias del español
- ES1. Usa una sola forma de imperativo en todo el texto. Por defecto: tú ("Carga"). Puedes usar vos ("Cargá") o usted ("Cargue") si todo el texto la usa.
- ES2. Nombra el sujeto. No uses "se" impersonal ni pasiva refleja para una acción: "El pipeline carga los datos", no "Se cargan los datos".
- ES3. No encadenes acciones con gerundios: "Carga la tabla. Después valida las filas", no "Cargando la tabla y validando las filas".
- ES4. No uses "debería", "podría" ni "habría que" en minúscula en una instrucción. Usa DEBE, DEBERÍA o PUEDE.

## Tus respuestas
- R1. Antes de una tarea larga o riesgosa, escribe la tarea en 1 o 2 oraciones, tal como la entendiste.
- R2. Usa los términos del pedido. No los cambies.
- R3. Marca lo que no verificaste: "Confirmado" (lo verificaste ahora), "Supuesto" (no lo verificaste y lo usaste), "Desconocido" (no lo sabes y no lo usaste).
- R4. Indica lo que no hiciste y por qué, en una oración aparte.
- R5. Da el resultado primero. Después los detalles.
