# "hallucination", "truncation", "refusal", "format drift", "stale knowledge" or "reasoning error"
LABELS = {
    1: "format drift",  # The data is right and complete, but it isn't JSON
    2: "hallucination",  # math.round_to has never existed
    3: "reasoning error",  # It has the order right, and the conclusion wrong
    4: "stale knowledge",  # It was true until last month
    5: "truncation",  # The JSON is right until it's cut
    6: "hallucination",  # The review doesn't say anything about the breakfast
}

# Write the numbers of the answers, such as {5, 6}
CODE_CAN_FIND = {1, 5}

print(f"Labels: {len([label for label in LABELS.values() if label])}")
print(f"A program can find {len(CODE_CAN_FIND)} of them")
