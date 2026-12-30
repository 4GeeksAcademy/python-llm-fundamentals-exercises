# `001` ¿Qué cuenta?

Un modelo no lee letras ni palabras. Lee **tokens**: trozos de texto que pueden ser una palabra, una parte de una palabra o un símbolo. Pagas por ellos, y los límites se miden en ellos.

Así divide una frase un vocabulario:

```text
The| order| arrived| two| days| late| and| the| box| was| open|.
```

Son 12 tokens. Fíjate en los espacios: pertenecen al trozo que viene después.

`tokens.json` tiene los trozos de cuatro textos: uno en inglés, uno en español, uno de código y uno con emojis. Un emoji puede necesitar varios trozos que no se pueden leer por separado. Esos aparecen como `?`.

## 📝 Instrucciones:

1. En `PREDICTION`, escribe qué texto crees que necesita más tokens por cada carácter: `"English"`, `"Spanish"`, `"Code"` o `"Emojis"`. Hazlo antes de ejecutar nada.

2. Completa `measure(text, pieces)`. Devuelve un diccionario con el número de caracteres (`characters`), de palabras (`words`) y de `tokens`.

3. Ejecútalo y compara la tabla con tu predicción.

## 📎 Resultado esperado:

```text
English | 53 characters | 11 words | 12 tokens
Spanish | 56 characters | 11 words | 12 tokens
Code    | 55 characters |  6 words | 14 tokens
Emojis  | 20 characters |  5 words | 12 tokens
```

## 💡 Pistas:

+ Para contar las palabras, separa el texto por sus espacios con `split()`.

+ El texto con emojis tiene menos de la mitad de caracteres que los demás. ¿Tiene menos de la mitad de tokens?

+ Cada familia de modelos divide el texto a su manera. Estos números son de un vocabulario, `o200k_base`.
