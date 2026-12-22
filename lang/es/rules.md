# Reglas propias del español

Estas reglas se suman a las reglas W, S, K, T, L y R. Los límites de la regla S2 cambian para el español:
instrucciones de 25 palabras o menos, descripciones de 30 palabras o menos.
El español usa más palabras que el inglés para la misma idea.

**ES1. Usa una sola forma de imperativo.** Por defecto, usa tú: "Carga la tabla."
Puedes usar vos ("Cargá") o usted ("Cargue") si todo el texto usa esa forma.
No uses el infinitivo como orden ("Cargar la tabla"): puede leerse como un sustantivo o un título.

> Mal: Cargá la tabla. Después validar las filas. Revise el log.
> Bien: Carga la tabla. Después valida las filas. Revisa el log.

**ES2. Nombra el sujeto.** No uses "se" impersonal ni pasiva refleja para una acción.
El lector no sabe quién hace la acción.

> Mal: Se cargan los datos y se validan los duplicados.
> Bien: El pipeline carga los datos. Después, el pipeline valida los duplicados.

**ES3. No encadenes acciones con gerundios.** Escribe cada acción en una oración.

> Mal: Leyendo la tabla de origen y comparándola con la tabla destino, informa las diferencias.
> Bien: Lee la tabla de origen. Compara la tabla de origen con la tabla destino. Informa las diferencias.

**ES4. No uses verbos modales en minúscula en una instrucción.** "Debería", "podría" y "habría que"
ocultan la fuerza de la instrucción. Usa DEBE, DEBERÍA o PUEDE (regla K1).

> Mal: Deberías validar la clave antes de cargar.
> Bien: DEBE validar la clave antes de la carga.
