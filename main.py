import os

lines = [
    "Sweet Iris Kitchen Perfume (original inspired-by; 50 g, 18%)",
    "Carrier: 41.0 g perfumer's alcohol (or 190-proof vodka)",
    "Top: 1.2 g pear fragrance oil; 0.5 g blackcurrant bud absolute",
    "Heart: 0.8 g iris/orris butter; 1.0 g jasmine absolute; 0.8 g orange blossom absolute",
    "Base: 1.7 g praline fragrance oil; 2.0 g vanilla oleoresin; 0.5 g patchouli oil; 0.5 g tonka bean absolute",
    "Total: 9.0 g scent + 41.0 g carrier = 50.0 g (0.1 g scale).",
    "Mix: in a clean glass bottle add base, heart, then top; swirl 1 minute. Add alcohol, cap, shake 30 seconds.",
    "Macerate: rest cool/dark 14 days, shake daily in week 1, rest 2 days, then bottle. Praline-vanilla leads; pear-blackcurrant sparkles first.",
    "Patch test: dab a drop inside the elbow, wait 24 hours, and do not use if it itches, burns or reddens.",
]

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
