# `006` Seis formas de fallar

"El modelo se equivocó" no te ayuda a arreglar nada. Cada tipo de fallo tiene una solución distinta, así que el primer paso es ponerle nombre:

| Etiqueta | Qué pasa |
| -------- | -------- |
| `hallucination` | Se inventa algo que no existe o que no está en el texto |
| `truncation` | La respuesta se corta antes de terminar |
| `refusal` | Se niega a responder algo razonable |
| `format drift` | El contenido es correcto, pero no respeta el formato que pediste |
| `stale knowledge` | Lo que dice era verdad, pero ha cambiado |
| `reasoning error` | Tiene los datos correctos y llega a una conclusión equivocada |

## 📝 Instrucciones:

1. Abre `answers.json`. Tiene seis respuestas malas, cada una con su pregunta y con los hechos.

2. En `LABELS`, escribe la etiqueta de cada una, exactamente como está en la tabla. Cada etiqueta aparece una vez.

## 📎 Resultado esperado:

```text
Different labels: 6
```

## 💡 Pistas:

+ Lee los hechos antes que la respuesta. Sin ellos, algunas respuestas malas parecen perfectas.

+ Pregúntate qué cambiarías para arreglarlo: ¿el límite de tokens, las instrucciones, los datos o el tipo de modelo?
