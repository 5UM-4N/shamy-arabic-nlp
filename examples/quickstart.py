"""Small tour of shamy-arabic-nlp. Run: python examples/quickstart.py"""
import os
import sys

# Let the example run straight from a clone, without installing the package first.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from shamy_arabic import (  # noqa: E402
    DialectClassifier,
    arabizi_to_arabic,
    is_arabizi,
    normalize,
    predict_dialect,
)

samples = [
    "أَحْمَد جداااا ٣",
    "مصرررر ٣",
    "ازيك يا باشا عامل ايه",
    "شلونك يا طويل العمر",
]
for s in samples:
    print(f"{s!r} -> normalize {normalize(s)!r} | dialect {predict_dialect(s)}")

print(arabizi_to_arabic("ezayak ya 7abibi, ana 3ayez a2ol 7aga"))
print("looks like Arabizi:", is_arabizi("ana 3ayez a2ol 7aga"))

clf = DialectClassifier().fit({
    "EGY": ["ازيك يا باشا عامل ايه", "انا رايح الشغل دلوقتي"],
    "GLF": ["شلونك يا طويل العمر", "وين رايح الحين"],
})
print("trained on 4 sentences:", clf.predict("شلونك عساك بخير"))
