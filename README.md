# The Product Photo Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![make.fun rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/mytlyy0745/u-namduong-product-photo-prompt-20261214/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard)
[![make.fun reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/mytlyy0745/u-namduong-product-photo-prompt-20261214/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

One reusable AI image prompt formula that turns any small product into a
studio-quality e-commerce photo: every photographic decision (background,
lighting, camera angle, lens, style) is locked as a fill-in slot with a
concrete default, plus a negative prompt, one filled example with a size
cue, a frame-fill scale rule for consistent crops, and a
reflection-control tip for glossy products — all in 771 characters /
102 words, ready to copy-paste.

## Entry

> Fill brackets:
> "[PRODUCT + color/material], centered hero shot, fills 80% frame, [BACKGROUND: seamless matte white/grey], [LIGHT: large softbox 45° left-front + bounce right, soft contact shadow], [ANGLE: eye-level 3/4], [LENS: 85mm, f/8], tack-sharp label, true colors, [STYLE: photorealistic studio e-commerce], 4:5"
> Negative: hands, props, clutter, blur, watermark, warped logo/text, extras.
> Example: "350ml matte sage ceramic mug, centered hero shot, fills 80% frame, seamless matte white, large softbox 45° left-front + bounce right, soft contact shadow, eye-level 3/4, 85mm f/8, tack-sharp glaze, true colors, photorealistic studio e-commerce, 4:5"
> Swap only PRODUCT/BACKGROUND; fixed light+lens = consistent grid. Glossy? add 'diffused strip reflection, no glare'.

## Run

```bash
python3 main.py
```

Writes the entry text to `/output/entry.txt` (falls back to `./entry.txt`
when `/output` is not writable). Standard library only, no dependencies.

Entry length: 771 characters, 102 words (gate: 1–780 characters, under 120 words).

## License

MIT — see [LICENSE](LICENSE).
