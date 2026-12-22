# Ejemplo: un prompt en español

Perfil: `prompts`. Idioma: español. El dominio es ficticio. Los problemas son comunes en prompts reales.

## Antes

```markdown
Hacé el merge del dataset de orders con el lookup de customers as needed. Se deben
validar los records duplicados según corresponda y después deployar. Leyendo la tabla,
deberías chequear algunos casos raros, etc. Dicho proceso tiene que correr correctamente
y devolver el output.
```

## Después

> Nota: el autor escribió los valores del texto Después. El skill no inventa valores: los pregunta, o los marca con `[VALUE NEEDED]`.

```markdown
Idioma: es. Idioma de respuesta: es. Código: en.

## Términos
| Concepto | es | Código |
|---|---|---|
| La tabla de pedidos que lee el pipeline | tabla de origen | `orders` |
| La tabla de clientes que el pipeline usa para completar datos | tabla de referencia | `customers` |
| Las columnas que identifican un pedido | clave de negocio | `order_id`, `source_code` |

## Reglas
- NO DEBE escribir en ninguna tabla. Todas las consultas son de solo lectura.
- Una fila con `customer_id` nulo cuenta como fila sin cliente en el paso 6.

## Pasos
1. Cuenta las filas de la tabla de origen.
2. Si el conteo es 0, detén la tarea. Informa "La tabla de origen está vacía."
3. Cuenta las claves de negocio que aparecen en 2 o más filas de la tabla de origen.
4. Si el conteo es mayor que 0, devuelve la tabla de verificaciones. Detén la tarea.
5. Haz un join de la tabla de origen con la tabla de referencia por `customer_id`.
6. Cuenta las filas de la tabla de origen sin `customer_id` en la tabla de referencia.
7. Si el conteo es mayor que 0, devuelve la tabla de verificaciones. Detén la tarea.
8. Despliega el job `orders_load` con `databricks bundle deploy -t staging`.

## Salida
Devuelve una función PySpark con esta firma: `check_orders(orders: DataFrame, customers: DataFrame) -> DataFrame`.
La función ejecuta los pasos 1 a 7. La función NO DEBE desplegar: el paso 8 queda fuera de la función.
La función devuelve una tabla con una fila por verificación ejecutada y estas columnas:

| Columna | Valores |
|---|---|
| `check` | `source_not_empty`, `unique_business_key`, `customer_found` |
| `row_count` | El conteo del paso: filas o claves |
| `status` | `PASS` o `FAIL` |

Ejemplo: `unique_business_key`, 3, `FAIL`.
Escribe el código, los comentarios del código y los valores de `check` y `status` en inglés.
```

## Qué cambió

| Regla | Cambio |
|---|---|
| L1 | El prompt indica el idioma de la prosa, el idioma de la respuesta y el idioma del código. |
| L3 | `orders`, `customers` y `customer_id` están entre backticks. No se traducen. |
| L4 | "lookup", "as needed", "records", "output", "chequear" y "deployar" eran palabras en inglés dentro de oraciones en español. Ahora: "tabla de referencia", "filas", "salida", "cuenta", "desplegar". |
| L4 | "merge", "join", "pipeline" y "job" son préstamos de la lista. |
| W1 | "merge" tenía dos significados posibles: escribir en una tabla destino o combinar dos tablas en una consulta. El autor eligió combinar, con "haz un join". Si el autor quería escribir, el paso dice "haz el merge". El skill pregunta al autor en este caso: no elige. |
| W6 | "deployar" no decía qué, dónde ni cómo. Ahora: el job `orders_load`, en el entorno `staging`, con un comando exacto, solo si los pasos anteriores no detienen la tarea. |
| W1, W2 | "dataset de orders" y "tabla" eran dos nombres para un concepto. Ahora: "tabla de origen", definida en Términos con su identificador. |
| W4 | El texto nuevo no tiene "según corresponda", "algunos", "etc." ni "correctamente". |
| W7 | "Dicho proceso" obligaba a buscar el sustantivo. |
| ES1 | "Hacé" (vos) y "deberías" (tú) mezclaban dos formas. Ahora todo el texto usa tú. |
| ES2 | "Se deben validar" no decía quién valida. Ahora cada paso empieza con el verbo. |
| ES3 | "Leyendo la tabla" encadenaba acciones. Ahora cada acción es un paso. |
| K1, K4 | El prompt dice qué está prohibido, con NO DEBE. |
| K3, T4 | El prompt dice cuándo parar y qué devolver. La salida lista todos los valores de `check` y `status`. |
| T6 | La verificación de tabla vacía es un paso, en el lugar donde ocurre. |
| T3 | Una versión anterior decía "lista las filas" en los pasos y "no lista filas" en la salida. Los 3 modelos de la prueba marcaron la contradicción. Ahora cada regla aparece una vez. |
| W6 | El paso 3 nombra la unidad del conteo: claves, no filas. |
