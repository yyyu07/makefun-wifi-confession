# Creative angle: a deadpan confession built on a specific nightly grudge --
# the insulting network name, the fish tank exile, and the ranked-match blame.
TEXT = (
    "I die at 11:47pm because you named me PrettyFlyForAWiFi, exiled me "
    "behind the fish tank, and still blame me when you lose a ranked match."
)

assert "\n" not in TEXT
assert "  " not in TEXT
# Exactly one sentence: a single terminal period.
assert TEXT.count(".") == 1 and TEXT.endswith(".")
assert len(TEXT) <= 280, len(TEXT)

print(TEXT)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
except OSError:
    pass
