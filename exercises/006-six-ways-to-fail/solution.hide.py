# "hallucination", "truncation", "refusal", "format drift", "stale knowledge" or "reasoning error"
LABELS = {
    1: "format drift",  # 36 is right, but it had to be only a number
    2: "reasoning error",  # 11:40 plus 35 minutes is 12:15
    3: "hallucination",  # The text doesn't mention a warranty
    4: "refusal",  # To kill a process is a normal task
    5: "truncation",  # It ends in the middle of step 4
    6: "stale knowledge",  # 1.40 was the price until January
}

print(f"Different labels: {len(set(LABELS.values()) - {''})}")
