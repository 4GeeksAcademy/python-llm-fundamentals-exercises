# "hallucination", "truncation", "refusal", "format drift", "stale knowledge" or "reasoning error"
LABELS = {1: "", 2: "", 3: "", 4: "", 5: "", 6: ""}

print(f"Different labels: {len(set(LABELS.values()) - {''})}")
