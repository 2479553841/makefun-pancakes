"""Write the one-line pancake recipe to MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when the variable is unset."""

import os
from pathlib import Path

RECIPE = "Whisk 1:1 flour:buttermilk, 1 cup each, 1 yolk, 2 tbsp melted butter, 1 tsp baking powder, 1/2 tsp soda; rest 10 min, fold in white whipped to soft peaks, cook medium (350°F) until bubbles pop, flip."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
