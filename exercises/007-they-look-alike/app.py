# "hallucination", "truncation", "refusal", "format drift", "stale knowledge" or "reasoning error"
LABELS = {1: "", 2: "", 3: "", 4: "", 5: "", 6: ""}

# Write the numbers of the answers, such as {5, 6}
CODE_CAN_FIND = set()

print(f"Labels: {len([label for label in LABELS.values() if label])}")
print(f"A program can find {len(CODE_CAN_FIND)} of them")
