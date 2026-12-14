#!/usr/bin/env python3
"""The Product Photo Prompt Formula — make.fun judged-artifact entry.

Writes the entry text to /output/entry.txt (falling back to ./entry.txt
when /output is not writable). Standard library only.
"""

ENTRY = """Fill brackets:
"[PRODUCT + color/material], centered hero shot, fills 80% frame, [BACKGROUND: seamless matte white/grey], [LIGHT: large softbox 45° left-front + bounce right, soft contact shadow], [ANGLE: eye-level 3/4], [LENS: 85mm, f/8], tack-sharp label, true colors, [STYLE: photorealistic studio e-commerce], 4:5"
Negative: hands, props, clutter, blur, watermark, warped logo/text, extras.
Example: "350ml matte sage ceramic mug, centered hero shot, fills 80% frame, seamless matte white, large softbox 45° left-front + bounce right, soft contact shadow, eye-level 3/4, 85mm f/8, tack-sharp glaze, true colors, photorealistic studio e-commerce, 4:5"
Swap only PRODUCT/BACKGROUND; fixed light+lens = consistent grid. Glossy? add 'diffused strip reflection, no glare'."""


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
