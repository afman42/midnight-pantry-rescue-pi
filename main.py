"""Write midnight pantry rescue congee recipe entry for make.fun."""

import os
from pathlib import Path


OUTPUT_NAME = "entry.txt"
ENTRY_TEXT = """MIDNIGHT MISO-OAT CONGEE (serves 1, 10 minutes)
Pantry: 60g rolled oats, 450ml water, 1 tbsp white miso, 1 tsp soy sauce, 1 egg, 80g frozen peas, 1 tsp sesame oil, chilli crisp, black pepper.
Ratio to remember: 1 part oats to 7.5 parts water by weight; 1 tbsp miso per 450ml is savoury, never salty.
1. Simmer oats and water 5 minutes, stirring often, until porridge-thick; add peas for the last 2 minutes.
2. Off the heat, whisk miso with 3 tbsp hot cooking liquid until smooth, then stir in with the soy (boiling dulls miso).
3. Slide the egg into the centre, cover 3 minutes: white just set, yolk runny. Or stir it through for egg-drop ribbons.
4. Finish with sesame oil, chilli crisp and plenty of pepper. Eat straight from the pan.
Pro tip: too thick? Loosen with hot water 1 tbsp at a time; oats keep drinking as they sit. No miso: 1 tsp soy, 1/2 tsp sugar, squeeze of lemon."""


def write_entry():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_NAME).write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
