# Audio, synchronization and post-render QA

## Audio
- Preserve separate narration and display-copy documents.
- Generate narration first; use ffprobe to measure exact duration.
- Scene timing must cover the whole voice track; add a short visual tail, never truncate.
- Prefer human review or neural Arabic TTS; document the voice backend and online/offline status.
- Word timestamps must come from alignment/subtitle metadata. If only phrase timing exists, label it phrase-level.
- Target -14 LUFS integrated for social; true peak <= -1 dBTP.
- Use FFmpeg loudnorm; run two-pass normalization for final masters.
- Music/SFX must be original or licensed; log exact credits and usage rights.

## QA output
Record:
- video codec, dimensions, fps, duration, audio codec
- decode status
- integrated loudness and true peak
- subtitle coverage and timing method
- Arabic shaping/font verification
- scene contact sheet path and sampled timecodes
- text bounds/overlap results
- manual listening/visual review status
- asset license audit
- user creative approval status (always PENDING until explicit user approval)

Automated checks cannot certify storytelling, cultural appropriateness, voice naturalness or aesthetic taste.
