"""Seriously Upgraded Fried Rice Recipe -- make.fun program/v1 entry.

Writes one complete fried-rice recipe as UTF-8 text to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, default "output").
Standard library only.
"""

import os
import sys
from pathlib import Path

RECIPE = """SMOKY GARLIC-BUTTER CHICKEN FRIED RICE
Upgrade: soy-caramel lacquer, crisp garlic chips, charred scallion oil.
Serves 2. 2 cups cold day-old rice; 200g chicken thigh, diced; 2 eggs; 60g peas+carrots; 3 scallions; 4 garlic cloves, sliced; 1 tbsp ginger, grated.
SAUCE: 1.5 tbsp soy, 1 tbsp oyster sauce, 1 tsp dark soy, 1 tsp sesame oil, 1 tsp sugar, 1/2 tsp white pepper.
1. Garlic in 1 tbsp oil, medium, 1 min, golden; lift chips out.
2. High heat: chicken 3 min, browned; push aside.
3. Eggs, medium-high, 45 sec, soft ribbons; set aside.
4. 1 tbsp butter, ginger, scallion whites, 30 sec.
5. Rice, high heat, press and toss, resting 30 sec between tosses, 2 min, until smoky.
6. Sauce round the wok edge, toss 1 min; peas+carrots 1 min; eggs back; top with chips and scallion greens.
VARIATIONS: shrimp, 2 min, or smoked tofu + 1 tsp chilli crisp.
TIPS: cold rice only; never crowd the wok; let rice rest untouched to char, not steam.
"""


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    out_dir = Path(argv[0] if argv else os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    print(f"wrote {target} ({len(RECIPE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
