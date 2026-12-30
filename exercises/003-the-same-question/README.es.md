# `003` La misma pregunta, cinco veces

Un modelo no busca la respuesta: elige cada token entre varios posibles. La **temperatura** dice cuánto puede alejarse del más probable. Con `0`, casi siempre elige el mismo. Con `1`, arriesga más.

## 📝 Instrucciones:

1. En `PREDICTION`, escribe cuántas respuestas **distintas** esperas de 5 con temperatura 0 y con temperatura 1. Por ejemplo, `{0: 3, 1: 3}`.

2. Completa `count_different(answers)`. Devuelve cuántas respuestas distintas hay. `"Purrista"`, `"purrista "` y `"Purrista."` son el mismo nombre: ignora las mayúsculas, los espacios de alrededor y el punto final.

3. Ejecútalo. El programa hace la misma pregunta 5 veces con cada temperatura: el nombre de una cafetería llevada por gatos.

4. En `TEMPERATURES`, elige `0` o `1` para cada tarea.

## 📎 Resultado esperado:

Sin clave, con las respuestas de ejemplo:

```text
Temperature 0 (example): 2 different answers
Temperature 1 (example): 5 different answers
```

Con tu modelo, los números serán distintos.

## 💡 Pistas:

+ Un `set` no guarda valores repetidos. Limpia cada respuesta antes de añadirla.

+ `strip()` quita los espacios de alrededor de un texto, y `rstrip(".")`, los puntos del final. El orden importa.

+ Con temperatura 0 también puede haber más de una respuesta: reduce los cambios, pero no promete que desaparezcan.

+ ¿Tienes una clave? Cada ejecución hace 10 llamadas. Si ves un error que menciona la temperatura, tu modelo no te deja cambiarla: elige otro de tu lista.
