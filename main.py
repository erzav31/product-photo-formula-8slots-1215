import os

ENTRY = """FORMULA: Studio photo of [product + material + color], [hero detail] facing camera, centered on [surface], seamless [background] backdrop, [lighting: softbox left at 45°, white reflector right], [angle: eye-level three-quarter], [lens: 85mm, f/8], [style: clean premium e-commerce], 4:5 crop, true colors, sharp label, soft shadow, wide margins, no hands, props, added text, glare or distortion.
EXAMPLE: Studio photo of a 250g amber glass honey jar, gold lid and cream label facing camera, centered on pale oak, seamless warm-white backdrop, softbox left at 45°, white reflector right, eye-level three-quarter, 85mm, f/8, clean premium e-commerce, 4:5 crop, true colors, sharp label, soft shadow, wide margins, no hands, props, added text, glare or distortion.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
