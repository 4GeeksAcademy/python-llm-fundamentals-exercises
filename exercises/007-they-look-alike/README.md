# `007` They Look Alike

Another six wrong answers. These ones are easier to confuse:

- A JSON that can't be read can be a `format drift` or a `truncation`. Look at **how it ends**.
- False data can be a `hallucination` or `stale knowledge`. Look at **if it was ever true**.

There is another useful question: **who can find this failure?** A program can notice that an answer isn't JSON without knowing anything about the subject. But if the answer is well written and false, the program needs the facts.

## 📝 Instructions:

1. Open `answers.json`. In `LABELS`, write the label of each answer. This time, they appear between 0 and 2 times.

2. In `CODE_CAN_FIND`, write the numbers of the answers in which a program can find the failure by trying to read the answer as JSON, without knowing the facts.

## 📎 Expected result:

```text
Labels: 6
A program can find 2 of them
```

## 💡 Hints:

+ `format drift` means that the content is right and complete. Is it complete in all of them?

+ To find the answers of `CODE_CAN_FIND`, look for the questions that ask for JSON.
