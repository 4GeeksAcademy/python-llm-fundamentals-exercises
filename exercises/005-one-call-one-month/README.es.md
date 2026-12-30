# `005` Una llamada, un mes

Una llamada parece casi gratis. Un asistente que trabaja todos los días no es una llamada.

Este recibe 800 preguntas al día, 30 días al mes. En cada llamada, envía 600 tokens y el modelo escribe 150. Los servicios cobran precios **distintos** por lo que envías (`input`) y por lo que escribe el modelo (`output`), y los dan en dólares **por millón de tokens**.

`prices.json` tiene tres precios inventados.

## 📝 Instrucciones:

1. En `PREDICTION`, escribe cuántas veces más caro es un mes con `Large` que con `Small`.

2. Completa `call_cost(input_tokens, output_tokens, price)`. `price` es un diccionario con `input` y `output`.

3. Completa `month_cost(one_call, calls_per_day, days)`.

4. El programa envía cuatro veces más tokens de los que recibe. En `COSTS_MORE`, escribe qué parte cuesta más, `"input"` u `"output"`.

## 📎 Resultado esperado:

```text
Small  | $0.00014 | $3.24
Medium | $0.00108 | $25.92
Large  | $0.00540 | $129.60
```

## 💡 Pistas:

+ Un precio "por millón" significa que al final divides entre 1.000.000.

+ Para `COSTS_MORE`, calcula las dos partes del precio de `Small`: 600 × 0,1 y 150 × 0,5. Después mira el resto.
