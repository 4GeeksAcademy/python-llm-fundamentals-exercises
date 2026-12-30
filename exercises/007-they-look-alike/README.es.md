# `007` Se parecen

Otras seis respuestas malas. Estas se confunden con más facilidad:

- Un JSON que no se puede leer puede ser un `format drift` o una `truncation`. Mira **cómo termina**.
- Un dato falso puede ser una `hallucination` o `stale knowledge`. Mira **si alguna vez fue verdad**.

Hay otra pregunta útil: **¿quién puede encontrar este fallo?** Un programa puede notar que una respuesta no es JSON sin saber nada del tema. Pero si la respuesta está bien escrita y es falsa, el programa necesita los hechos.

## 📝 Instrucciones:

1. Abre `answers.json`. En `LABELS`, escribe la etiqueta de cada respuesta. Esta vez, aparecen entre 0 y 2 veces.

2. En `CODE_CAN_FIND`, escribe los números de las respuestas en las que un programa puede encontrar el fallo intentando leer la respuesta como JSON, sin conocer los hechos.

## 📎 Resultado esperado:

```text
Labels: 6
A program can find 2 of them
```

## 💡 Pistas:

+ `format drift` significa que el contenido es correcto y está completo. ¿Está completo en todas?

+ Para encontrar las respuestas de `CODE_CAN_FIND`, busca las preguntas que piden JSON.
