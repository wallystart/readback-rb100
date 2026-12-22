Idioma: es. Idioma de respuesta: es. Código: en.

Revisa el archivo `config/pipelines.yml`.

1. Lista cada pipeline que no tiene la clave `owner`.
2. Lista cada pipeline que tiene `schedule` en blanco.
3. Si las dos listas están vacías, responde "Configuración completa." y detén la tarea.
4. Si alguna lista tiene elementos, devuelve una tabla con las columnas `pipeline` y `problema`. Los valores de `problema` son `missing_owner` o `missing_schedule`.

NO DEBE modificar ningún archivo.
