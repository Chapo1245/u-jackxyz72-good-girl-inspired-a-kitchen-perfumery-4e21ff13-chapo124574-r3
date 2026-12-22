import os

RECIPE = """Good Girl-Inspired Kitchen Perfume (50.0g spray, not an exact copy)
Use cosmetic fragrance oils for each note + perfumer's alcohol (carrier, not a scent note). Weigh on a 0.1g scale.
HEART (bright floral): tuberose 1.5g, jasmine sambac 1.1g
MIDDLE: coffee 0.9g, cacao 0.8g
BASE (sweet): almond 0.9g, tonka bean 0.6g, vanilla 0.7g
CARRIER: perfumer's alcohol 43.5g
Total 50.0g (13% fragrance).
Mix: 1) Pour alcohol into a clean amber glass spray bottle. 2) Add base, then coffee/cacao, then florals last so the heart stays bright; cap and shake 30 seconds. 3) Label with the date.
Macerate/cure: keep sealed, dark and cool for 14 days. Shake 10 seconds daily in week 1, every other day in week 2. Test on paper on day 14; if sharp, rest 7 more days.
Safety: patch-test a pea-size spray inside the elbow and wait 24 hours; do not use if red, itchy or sore. Avoid eyes, broken skin and almond allergy. Alcohol is flammable: keep from flames and children. Store dark; use within 6 months."""


def main():
    assert 1 <= len(RECIPE) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
