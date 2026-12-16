# Arabic RTL and typography reference

## Correct rendering model

Arabic text is stored in logical Unicode order. Rendering requires bidirectional layout plus script shaping: contextual joining forms, ligatures, mark positioning and glyph ordering. Do not reverse strings to simulate RTL.

Preferred options:
1. Browser/HTML: use a proper Arabic font, `dir="rtl"`, `lang="ar"`, CSS logical properties and a browser shaping stack.
2. Native graphics: Pango/HarfBuzz with an Arabic-capable font.
3. Pillow: use a build with libraqm and pass `direction="rtl"` and `language="ar"` to text drawing/measurement.

Pillow's `direction` parameter requires libraqm. If unavailable, fail clearly or use a supported shaping stack; do not silently output disconnected glyphs.

## Font checklist

- Prefer Noto Sans Arabic, Noto Kufi Arabic, IBM Plex Sans Arabic or another properly licensed family.
- Bundle fonts only when their license permits redistribution; retain the license and attribution file.
- Verify Arabic, Arabic-Indic and Western digits, punctuation, tatweel, diacritics, Persian characters if needed, and mixed Arabic/Latin product names.
- Use real font weights; avoid synthetic bold if a real weight exists.

## Layout checklist

- Set direction and language at the text container, not only individual words.
- Use logical CSS properties (`margin-inline-start`, `padding-inline-end`, `text-align: start`) instead of hard-coded left/right assumptions.
- Keep punctuation attached to the intended phrase.
- Test parentheses, colon, slash, percentages, URLs and Latin acronyms embedded in Arabic.
- Avoid line breaks between a word and its punctuation; use phrase-aware wrapping.
- Keep diacritics within safe bounds; use adequate line height.
- Test the final rasterized frame, not just the source string.

## Minimal Pillow test

```python
from PIL import Image, ImageDraw, ImageFont, features

assert features.check("raqm"), "Pillow must be built with libraqm for correct Arabic RTL"
font = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf", 64)
image = Image.new("RGB", (1000, 180), "#101827")
draw = ImageDraw.Draw(image)
draw.text((950, 50), "العربية تُصمَّم وتتحرّك بشكل صحيح", font=font,
          fill="white", anchor="ra", direction="rtl", language="ar")
image.save("arabic-rtl-check.png")
```

## Source documentation

- HarfBuzz shaping concepts: https://harfbuzz.github.io/shaping-concepts.html
- HarfBuzz Arabic shaping model: https://harfbuzz.github.io/opentype-shaping-models.html
- Pillow ImageFont direction/language API: https://pillow.readthedocs.io/en/stable/reference/ImageFont.html
