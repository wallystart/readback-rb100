# Palabras a evitar (es)

Estas palabras obligan al lector a adivinar. Cada entrada da un reemplazo.
El paquete opcional de Vale en `tools/vale/styles/ReadbackES/` detecta la mayoría.

## Fuerza oculta

| Evitar | Escribir |
|---|---|
| debería, tendría que, habría que | DEBE o DEBERÍA (ver regla K1) |
| podría, puede que, quizás | PUEDE, o la condición |
| intentar, tratar de, procurar | DEBE, más la condición de parada |
| idealmente, preferentemente, se recomienda | DEBERÍA, más la razón para no hacerlo |
| tener cuidado con | La regla exacta: "NO DEBE escribir en producción." |

## Condición oculta

| Evitar | Escribir |
|---|---|
| según corresponda, cuando sea necesario, de ser necesario, si fuera necesario, en caso de ser necesario | "Si <condición>, <acción>." |
| adecuado, apropiado, pertinente, oportuno, conveniente | El criterio: "las tablas con más de 1.000 filas" |
| a veces, normalmente, generalmente, habitualmente, por lo general | La condición: "Si el archivo es un CSV, ..." |
| en lo posible, en la medida de lo posible | La condición, o borra la frase |

## Calidad oculta

| Evitar | Escribir |
|---|---|
| correctamente, debidamente, adecuadamente | El resultado esperado: "El conteo coincide con el conteo de origen." |
| asegurarse de, asegurar, garantizar | "Verifica que X. Si X es falso, <acción>." |
| gestionar, manejar, tratar | La acción: reintentar, omitir, detener, informar |
| robusto, integral, eficiente, óptimo | La propiedad medible, o borra la palabra |
| limpiar (datos) | Las reglas: quitar espacios, eliminar duplicados por la clave K |

## Cantidad oculta

| Evitar | Escribir |
|---|---|
| algunos, varios, diversos, muchos, unos pocos | El número o la lista completa |
| grande, chico, pesado | El umbral: "más de 10 GB" |
| reciente, pronto, rápido | El tiempo: "en los últimos 7 días", "en 5 minutos" |
| para el viernes, la semana que viene, fin de mes, a la brevedad, cuanto antes | Fecha, hora y zona horaria: "2027-01-08 17:00 America/Argentina/Buenos_Aires" |
| 1/2, 3/4 (como número) | `0.5`, `0.75` o "la mitad" |
| 1.000, 1,000 (como número) | `1000` o "mil" |
| 10% más, 10% menos | La base: "10% del costo mensual" |
| etc., entre otros, y demás | La lista completa, o "por ejemplo:" antes de una lista parcial |

## Palabras poco claras

| Evitar | Escribir |
|---|---|
| p. ej., p.ej. | por ejemplo |
| y/o | "A, B o los dos" |
| dicho, dicha, el mismo, la misma, lo anterior, el mencionado | el sustantivo |
| simplemente, solo hay que, obviamente | borra la palabra |
| arriba, abajo (en prompts y chats) | el nombre de la sección o el ID |
| se carga, se valida, se debe (acción sin sujeto) | el sujeto: "El pipeline carga", "Valida" |
