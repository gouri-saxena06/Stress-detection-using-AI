"""
Generates a labeled CSV dataset of short journal/chat-style texts
labeled as stressed (1) or not stressed (0), for training the
text-based stress detection model.
"""
import csv
import random

random.seed(42)

# --- Building blocks -------------------------------------------------

stress_subjects = [
    "my exams", "this project", "my job", "the deadline", "my finances",
    "my relationship", "work", "my thesis", "the presentation", "my boss",
    "college applications", "my health", "the move", "this deadline",
    "my inbox", "the interview", "family stuff", "my schedule", "the exam",
    "this assignment", "the meeting tomorrow", "my workload", "everything",
]

stress_feelings = [
    "overwhelmed", "anxious", "exhausted", "stressed out", "on edge",
    "panicked", "burned out", "so tense", "completely drained",
    "like I can't breathe", "close to breaking down", "restless",
    "constantly worried", "unable to focus", "irritable", "helpless",
]

stress_templates = [
    "I feel so {feel} because of {subj}.",
    "I can't stop thinking about {subj}, it's making me {feel}.",
    "{subj} is stressing me out so much right now.",
    "I haven't slept properly because I'm {feel} about {subj}.",
    "Every time I think about {subj} my chest tightens up.",
    "I'm {feel} and I don't know how I'll get through {subj}.",
    "The pressure from {subj} is too much to handle.",
    "I keep crying because of {subj}, I just can't cope anymore.",
    "My heart is racing again thinking about {subj}.",
    "I feel like I'm drowning in {subj} with no time left.",
    "I'm so behind on {subj} and it's giving me panic attacks.",
    "I can't eat properly, {subj} has me completely {feel}.",
    "There's too much on my plate with {subj}, I'm about to snap.",
    "I dread waking up because of {subj}.",
    "I feel trapped and {feel} about {subj}, there's no way out.",
    "My hands are shaking just thinking about {subj}.",
    "I've been having headaches nonstop because of {subj}.",
    "I snapped at my friend today, {subj} has me so {feel}.",
    "I'm running on no sleep and {subj} keeps piling up.",
    "Nothing I do feels like enough, {subj} is crushing me.",
]

calm_subjects = [
    "my weekend", "the walk this morning", "my garden", "dinner with friends",
    "the new book I'm reading", "my vacation plans", "the weather today",
    "our movie night", "the recipe I tried", "my workout", "the concert",
    "my new hobby", "the quiet afternoon", "our trip", "my morning coffee",
    "the beach", "our picnic", "the podcast I listened to", "my art project",
    "the sunset", "my meditation session", "the game we played",
]

calm_feelings = [
    "relaxed", "content", "happy", "at peace", "refreshed", "grateful",
    "calm", "energized", "cheerful", "well rested", "optimistic",
    "comfortable", "carefree", "in a great mood", "satisfied",
]

calm_templates = [
    "I feel really {feel} after {subj}.",
    "{subj} was lovely, I feel {feel} today.",
    "I'm looking forward to {subj}, it always makes me {feel}.",
    "Had a great time with {subj}, feeling {feel} now.",
    "I feel {feel} and things are going smoothly with {subj}.",
    "Nothing much going on, just enjoying {subj} and feeling {feel}.",
    "I took some time for {subj} and now I feel {feel}.",
    "Everything is under control, {subj} went really well.",
    "I finished {subj} early and now I can relax.",
    "I'm feeling {feel}, {subj} was exactly what I needed.",
    "Life feels balanced lately, especially with {subj}.",
    "I had a peaceful evening thanks to {subj}.",
    "I slept really well and {subj} this morning was nice.",
    "I'm in no rush today, just enjoying {subj}.",
    "Things are calm right now, {subj} was a nice break.",
    "I feel {feel}, everything with {subj} is going as planned.",
    "Just a normal, easy day - {subj} and feeling {feel}.",
    "I laughed so much during {subj}, feeling {feel} now.",
    "I'm proud of how {subj} turned out, feeling {feel}.",
    "Taking it slow today, {subj} left me feeling {feel}.",
]

# Extra plain examples (no template) for variety
extra_stress = [
    "I have three deadlines this week and I don't think I can make any of them.",
    "I can't remember the last time I felt calm, work never stops.",
    "My manager keeps piling on more tasks and I'm about to break.",
    "I feel like I'm failing at everything right now.",
    "The anxiety before exams is unbearable this year.",
    "I've been grinding my teeth at night from all the pressure.",
    "I'm terrified I'll miss the deadline and lose the client.",
    "Too many things are due at once and I feel paralyzed.",
    "I keep getting migraines from the stress at work.",
    "I don't have a single free moment this week, it's exhausting.",
    "My to-do list keeps growing and I can't keep up.",
    "I feel like I'm constantly on the verge of a breakdown.",
    "The bills are piling up and I can't stop worrying about money.",
    "I haven't had a proper break in weeks and I'm running on empty.",
    "Everyone is depending on me and I feel like I'll let them all down.",
]

extra_calm = [
    "Just finished a great workout, feeling strong and clear headed.",
    "Spent the afternoon reading in the park, very peaceful.",
    "Work has been steady and manageable this week.",
    "I organized my schedule and now everything feels doable.",
    "Had a nice long chat with an old friend today.",
    "The team meeting went smoothly and we're ahead of schedule.",
    "I planted some flowers in the garden this morning.",
    "Cooked a nice meal and watched a movie tonight.",
    "Woke up early and enjoyed a quiet cup of coffee.",
    "Finished all my tasks for today with time to spare.",
    "Took the dog for a long walk, it was a beautiful day.",
    "I'm proud of the progress I've made this month.",
    "Everything is going according to plan for the trip.",
    "I feel well prepared for tomorrow's presentation.",
    "Had a relaxing bath and an early night, feeling great.",
]

def build_examples(templates, subjects, feelings, label, n):
    rows = []
    combos = set()
    while len(rows) < n:
        t = random.choice(templates)
        s = random.choice(subjects)
        f = random.choice(feelings)
        text = t.format(subj=s, feel=f)
        if text in combos:
            continue
        combos.add(text)
        rows.append((text, label))
    return rows

rows = []
rows += build_examples(stress_templates, stress_subjects, stress_feelings, 1, 180)
rows += build_examples(calm_templates, calm_subjects, calm_feelings, 0, 180)
rows += [(t, 1) for t in extra_stress]
rows += [(t, 0) for t in extra_calm]

random.shuffle(rows)

with open("/home/claude/stress_detector/dataset.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["text", "label"])
    writer.writerows(rows)

print(f"Wrote {len(rows)} rows to dataset.csv")
print(f"Stressed: {sum(1 for _, l in rows if l == 1)}, Calm: {sum(1 for _, l in rows if l == 0)}")
