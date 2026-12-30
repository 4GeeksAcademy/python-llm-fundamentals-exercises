# `004` ¿Cuál era mi número de pedido?

Un modelo no recuerda nada. En cada llamada, el programa envía otra vez toda la conversación. Cuando ya no cabe, algo tiene que quedarse fuera.

En `conversation.json`, una persona escribe 4 mensajes a una tienda de plantas. El último es:

> "Genial. ¿Cuál era mi número de pedido?"

¿Lo sabrá el modelo? Depende de lo que envíe tu programa.

## 📝 Instrucciones:

1. En `PREDICTION`, escribe `True` o `False`: con un presupuesto de 200 tokens, ¿verá el modelo el número de pedido?

2. Completa `fit(messages, budget)`. Cada mensaje tiene sus `tokens`. La función devuelve los mensajes que envías:
   - **Siempre** conserva el primero, el mensaje `system`.
   - Después añade los más recientes, hacia atrás, mientras quepan.
   - Se detiene en el **primero** que no cabe, para que la conversación no tenga huecos.
   - Los devuelve en su orden original.

## 📎 Resultado esperado:

```text
Budget 200: 4 messages, 155 tokens. Is the order number there? False
Budget 400: 8 messages, 360 tokens. Is the order number there? True
```

## 💡 Pistas:

+ Empieza la suma con los tokens del mensaje `system`. También usa el presupuesto.

+ `reversed()` recorre una lista desde el final. Después tienes que volver a darle la vuelta al resultado.

+ ¿Cómo evitarías perder el número de pedido? Podrías guardarlo en el mensaje `system` o enviar un resumen de los mensajes antiguos.
