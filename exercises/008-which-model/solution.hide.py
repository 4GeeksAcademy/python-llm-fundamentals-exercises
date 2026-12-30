TASKS = {
    "A": "Add the taxes to 5,000 prices",
    "B": "Say if each of 20,000 short reviews a day is positive or negative",
    "C": "Write a proposal for an important customer from a 10-page document",
    "D": "Organize the shifts of 30 people with 12 restrictions, and explain each decision",
    "E": "Check that an email address has an @",
    "F": "Detect the language of each message in a chat, without making the customer wait",
}

# Each task has an option ("none", "small", "large" or "reasoning") and a reason
CHOICES = {
    "A": ("none", "It's an exact calculation, and a mistake costs money"),
    "B": ("small", "The task is short and simple, and it's repeated many times"),
    "C": ("large", "The text is long, and the quality of the writing matters"),
    "D": ("reasoning", "There are many restrictions, and each decision changes the others"),
    "E": ("none", "One line of code does it, and it's always right"),
    "F": ("small", "It's simple, and the customer can't wait"),
}

for task, (option, reason) in CHOICES.items():
    print(f"{task}: {option}")
