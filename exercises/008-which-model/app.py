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
    "A": ("", ""),
    "B": ("", ""),
    "C": ("", ""),
    "D": ("", ""),
    "E": ("", ""),
    "F": ("", ""),
}

for task, (option, reason) in CHOICES.items():
    print(f"{task}: {option}")
