
import csv
import os
import spacy

from spacy.matcher import PhraseMatcher

# Only the tokenizer is needed for phrase matching, so use a blank English
# pipeline instead of loading the full en_core_web_sm model (saves memory).
nlp = spacy.blank("en")

matcher = PhraseMatcher(
    nlp.vocab,
    attr="LOWER"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SKILL_FILE = os.path.abspath(
    os.path.join(
        BASE_DIR,
        "..",
        "skills",
        "skills.csv"
    )
)
print(SKILL_FILE)
with open(SKILL_FILE, newline="", encoding="utf-8") as file:
    skills = [
        row["skill"].strip()
        for row in csv.DictReader(file)
        if row.get("skill") and row["skill"].strip()
    ]

patterns = [
    nlp.make_doc(skill)
    for skill in skills
]

matcher.add(
    "SKILLS",
    patterns
)


def extract_skills(text):

    doc = nlp(text)

    matches = matcher(doc)

    found = set()

    for _, start, end in matches:

        found.add(
            doc[start:end].text
        )

    return sorted(found)