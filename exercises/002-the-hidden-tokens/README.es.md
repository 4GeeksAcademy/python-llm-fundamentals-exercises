# `002` Los tokens escondidos

Has contado los tokens en tu ordenador. Ahora envías el prompt a un modelo, y el servicio también te dice cuántos ha contado. **No son los mismos.**

Hay dos motivos. El servicio añade tokens que no ves, para separar los mensajes. Y cada familia de modelos divide el texto con su propio vocabulario.

Tu cuenta es una estimación. La del servicio es la que pagas.

## 📝 Instrucciones:

1. Completa `extra_tokens(local, service)`. Devuelve cuántos tokens más ha contado el servicio.

2. Completa `extra_percent(local, service)`. Devuelve la misma diferencia como porcentaje de la cuenta local, redondeada a un número entero.

3. Ejecútalo. El programa envía la misma frase en inglés y en español con `ask()`, de `llm.py`. Ese archivo ya está escrito.

4. En `WHICH_ONE_YOU_PAY`, escribe `"local"` o `"service"`.

## 📎 Resultado esperado:

Sin clave, con las respuestas de ejemplo:

```text
English (example): 19 here, 26 in the service. 7 more, 37%
Spanish (example): 19 here, 27 in the service. 8 more, 42%
```

Con tu modelo, los números serán distintos.

## 💡 Pistas:

+ Un porcentaje es la diferencia dividida entre la cuenta local y multiplicada por 100. `round()` te da el número entero.

+ En un mensaje corto, los tokens escondidos son una parte grande. ¿Qué pasa con un texto de 5.000 tokens?

+ ¿Tienes una clave? La página `000` explica cómo usar tu modelo. Cada ejecución hace 2 llamadas.
