#!/usr/bin/env python3
"""Write the 1 kg high-protein pizza pitch to /output/entry.txt.

Stdlib only. The pitch is a fixed string: a chickpea-flour crust
pizza with real, believable protein maths adding up to 100 g.
"""

import os

PITCH = (
    "Tonight, bake the 1 kg pizza that eats like a cheat meal and works "
    "like a gym meal. A chickpea-flour crust \u2014 150 g flour, two eggs "
    "\u2014 bakes crisp, golden and blistered at the edges in a 220\u00b0C "
    "home oven, no kneading, no proving. Top it with rich tomato sauce "
    "with a pinch of smoky paprika, 120 g shredded chicken, "
    "80 g bubbling mozzarella and sweet peppers. The maths: 33 g protein "
    "from the flour, 12 g from the eggs, 37 g from the chicken, 18 g from "
    "the cheese \u2014 100 g protein in one whole kilo of pizza. One tray, "
    "one oven, dinner sorted."
)


def main():
    text = PITCH.strip()
    assert 1 <= len(text) <= 600, f"pitch is {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
