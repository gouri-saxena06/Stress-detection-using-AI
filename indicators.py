"""
Lightweight lexicon-based helper that highlights *which* words/phrases
in a piece of text look stress-related. This runs alongside the ML
model purely for explainability in the UI (it does not affect the
model's prediction).
"""
import re

STRESS_LEXICON = [
    "overwhelmed", "anxious", "anxiety", "exhausted", "stressed", "stress",
    "panicked", "panic", "burned out", "burnout", "tense", "drained",
    "can't breathe", "cant breathe", "breaking down", "restless", "worried",
    "worry", "unable to focus", "irritable", "helpless", "can't sleep",
    "cant sleep", "haven't slept", "crying", "can't cope", "cant cope",
    "pressure", "deadline", "deadlines", "chest tightens", "heart racing",
    "heart is racing", "drowning", "behind on", "panic attack", "panic attacks",
    "no time", "too much", "snap", "snapped", "dread", "trapped", "shaking",
    "headache", "headaches", "migraine", "migraines", "running on empty",
    "no free moment", "no sleep", "on edge", "grinding my teeth", "terrified",
    "paralyzed", "failing", "falling behind", "can't keep up", "cant keep up",
]

# Compile as a single regex, longest phrases first so multi-word hits win
_PATTERNS = sorted(STRESS_LEXICON, key=len, reverse=True)
_REGEX = re.compile(r"\b(" + "|".join(re.escape(p) for p in _PATTERNS) + r")\b", re.IGNORECASE)


def find_indicators(text: str):
    """Return a sorted list of unique stress-related phrases found in text."""
    matches = {m.group(0).lower() for m in _REGEX.finditer(text)}
    return sorted(matches)
