import os

ENTRY = """Cheese-Crust Rice Cake (2 AM, one pan)
Exactly 3 ingredients: 200 g cold leftover cooked rice, 1 egg (50 g), 40 g grated vegetarian cheddar.
1. Fork rice, egg and half the cheese in a bowl, 30 seconds; cold rice is the glue.
2. Press into a dry 20 cm nonstick pan, 1.5 cm thick; scatter remaining cheese on top.
3. Medium heat, untouched, 4 minutes, until deep-gold and crisp-edged; cheese fat stops sticking, so no oil.
4. Flip once, 2 minutes. Rest 1 minute, cut into 4 wedges.
Crisp, salty, chewy-centred: fried rice and grilled cheese had a 2 AM baby. One bowl, one pan, 8 minutes.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
