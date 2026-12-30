# `001` What Does It Count?

A model doesn't read letters or words. It reads **tokens**: pieces of text that can be a word, a part of a word or a symbol. You pay for them, and the limits are measured in them.

This is how one vocabulary divides a sentence:

```text
The| order| arrived| two| days| late| and| the| box| was| open|.
```

They are 12 tokens. Look at the spaces: they belong to the piece that comes after them.

`tokens.json` has the pieces of four texts: one in English, one in Spanish, one of code and one with emojis. An emoji can need several pieces that aren't readable on their own. Those appear as `?`.

## 📝 Instructions:

1. In `PREDICTION`, write which text you think needs the most tokens for each character: `"English"`, `"Spanish"`, `"Code"` or `"Emojis"`. Do it before you run anything.

2. Complete `measure(text, pieces)`. It returns a dictionary with the number of `characters`, `words` and `tokens`.

3. Run it, and compare the table with your prediction.

## 📎 Expected result:

```text
English | 53 characters | 11 words | 12 tokens
Spanish | 56 characters | 11 words | 12 tokens
Code    | 55 characters |  6 words | 14 tokens
Emojis  | 20 characters |  5 words | 12 tokens
```

## 💡 Hints:

+ To count the words, separate the text by its spaces with `split()`.

+ The text with emojis has less than half the characters of the others. Does it have less than half the tokens?

+ Each family of models divides the text in its own way. These numbers are from one vocabulary, `o200k_base`.
