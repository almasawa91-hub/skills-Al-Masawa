# Arabic RTL and typography checklist

- Use HarfBuzz shaping and FriBiDi bidi resolution through libraqm/Pango or Chromium.
- In Pillow use `direction="rtl", language="ar"`; verify `PIL.features.check("raqm")`.
- Never reverse Arabic codepoints manually.
- Prefer Noto Sans Arabic for long copy and Noto Kufi Arabic for short headlines; confirm font version and OFL notices.
- Keep Arabic and embedded Latin runs as separate direction-aware spans when possible.
- Test: لا، لأ، لإ، لآ, ة, ى, ئ, ؤ, diacritics, punctuation, Arabic-Indic and Western numerals.
- Use logical Unicode order in source files; renderer handles visual order.
- Avoid letter-by-letter animation. Reveal stable shaped words with masks or opacity.
- Measure rendered text bounds with the actual font and shaping engine before drawing.
- Safe layout for 1080×1920: 86 px side margins, headline 64–104 px, body 42–56 px, captions 30–40 px; reserve lower 18% for platform UI.
- Verify contrast, line breaks, diacritics and clipping from a rendered contact sheet, not only from source strings.
