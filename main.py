"""Write a midnight pantry rescue recipe card to entry.txt."""

import os
from pathlib import Path

RECIPE = """Midnight Pantry Rescue: Crispy Chickpea Rice Skillet (1 serving, 15 min)
150 g cooked leftover rice
120 g canned chickpeas, drained, patted dry
15 g olive oil
2 g smoked paprika, 1 g cumin, 1 g garlic powder
3 g salt, 1 g black pepper
10 g lemon juice, 5 g honey
30 g frozen peas (optional)
20 g grated cheese or 15 g tahini (optional)
1. Heat oil in a wide pan, medium-high. Chickpeas in one layer; leave
3 min untouched to crisp and blister.
2. Add spices, salt, pepper; cook 1 min until toasty, not burnt.
3. Add rice, press flat, cook 3-4 min until bottom grains are golden
and crisp at the edges.
4. Stir in peas, lemon, honey; toss 1 min to glaze.
5. Off heat, add cheese or tahini. Eat from the pan.
Pro tip: dry chickpeas + hot uncrowded pan = crunch; wet ones only
steam. Taste before serving - a pinch more salt or lemon wakes it up.
Ratio: 5 rice : 4 chickpeas : 1 oil.
"""


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
