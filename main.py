"""A kitchen-table sandalwood perfume, weighed in grams.

Inspired by the published Santal 33 notes -- sandalwood, cardamom,
iris, violet, ambrox, leather, papyrus, cedar -- scaled to a
100 gram beginner batch with maceration and a patch-test warning.
The gate wants one text of at most 1000 characters in
/output/entry.txt.
"""

from pathlib import Path

CAP = 1000
RECIPE = (
    "Kitchen-table Santal, 100 g batch. Weigh into a clean glass bottle: "
    "perfumer's alcohol 78 g, sandalwood oil 6 g, cedarwood oil 3 g, "
    "cardamom oil 1.5 g, iris butter (or orris) 2 g, violet leaf absolute 0.5 g, "
    "ambroxan 4 g, leather accord 2 g, papyrus oil 1.5 g, iso E super 1.5 g. "
    "Add the thick and powdery parts first, swirl until dissolved, then add "
    "alcohol last. Cap, shake 30 seconds, label with the date. Macerate in a "
    "dark cupboard 3 weeks, shaking gently every few days; rest 48 hours after "
    "the last shake, then decant into a spray bottle, leaving any sediment "
    "behind. Cure one more week before judging it -- the cardamom sparkle "
    "settles into creamy sandalwood and dry leather. WARNING: patch-test a "
    "drop on your inner elbow and wait 24 hours before wearing; stop if it "
    "itches or reddens, keep away from eyes and flames, and never ingest."
)


def destination() -> Path:
    sealed = Path("/output")
    folder = sealed if sealed.is_dir() else Path.cwd() / "output"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    text = RECIPE.strip()
    if not 1 <= len(text) <= CAP:
        raise ValueError(f"recipe must be 1..{CAP} characters")
    destination().write_text(text, encoding="utf-8")
    print(f"{text}  [{len(text)}/{CAP} chars]")


if __name__ == "__main__":
    main()
