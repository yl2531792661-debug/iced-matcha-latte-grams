"""Iced matcha latte in grams for a make.fun bounty.

Ratios first, layering second; the temperature tip is the sharp edge.
Revised after a local run: 418 chars, inside the 500 cap.
"""
import os

ENTRY = """Iced Matcha Latte (350 ml)
4 g ceremonial matcha + 60 g water at 75°C: whisk in a W motion for 20 seconds until glossy foam forms, no clumps.
Glass: 120 g ice, 180 g cold milk, 12 g honey or sugar syrup; stir once.
Pour the matcha slowly over the back of a spoon so it layers green on white.
Tip: water above 80°C turns matcha bitter; whisking at 1:15 matcha-to-water keeps it vivid, never muddy. Stir before drinking."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 500
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
