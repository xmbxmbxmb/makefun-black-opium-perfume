# Entry for a make.fun contest.
# Entry for a make.fun contest. Keep everything else unchanged.
"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = "Dark Coffee Gourmand EdP (10 g, 20%)\nIngredients:\n * Dark coffee CO2: 0.45 g\n * Vanilla absolute: 0.40 g\n * Patchouli EO: 0.30 g\n * Cedarwood EO: 0.25 g\n * Jasmine absolute: 0.20 g\n * Orange blossom abs.: 0.15 g\n * Pear accord: 0.15 g\n * Pink pepper CO2: 0.10 g\n * Perfumer's alcohol (95-96%): 8.00 g\nSteps:\n * Weigh oils/absolutes (base notes first: patchouli, cedar, vanilla, coffee; then florals, pear, pink pepper) into a clean 15 ml amber bottle.\n * Swirl gently and rest 24 hrs.\n * Add alcohol, cap tightly, and swirl.\nMaceration:\nCure in a cool, dark spot for 3–4 weeks, swirling occasionally so bitter coffee and vanilla deepen.\nSafety:\nKeep dilution <=20% and check IFRA limits for jasmine, orange blossom, and pink pepper. Do a 48-hr inner-arm patch test before wear; stop if irritated. Avoid eyes, sun, flames, and children."
assert 1 <= len(ENTRY) <= 1000

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
# End of entry.
# End of entry.
# Revision alpha for makefun-black-opium-perfume.
# Revision alpha for makefun-black-opium-perfume.
# Revision beta for makefun-black-opium-perfume.
# Revision beta for makefun-black-opium-perfume.
