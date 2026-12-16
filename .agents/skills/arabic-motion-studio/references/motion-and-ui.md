# Motion design and simulated UI patterns

## Motion principles
- Every movement has a semantic cause: focus, hierarchy, connection, progress or transition.
- Use anticipation, action, settle and hold.
- Use cubic Bezier/spring easing with controlled damping; no perpetual decorative motion unless it serves ambience.
- Keep connected lines attached to moving anchor points.
- Use a consistent camera and light direction across each scene.
- Use depth layers with restrained radial light, particles, blur and parallax.
- Transition out all temporary highlights, cursors and overlays; do not leave stale artifacts.

## Software UI simulation
A product explainer should demonstrate state change rather than display a static screenshot:
1. File explorer: folders expand; selected file highlights; path updates.
2. Diff: one cursor stays anchored to the current line; insertion/deletion highlights appear in sequence; line numbers remain aligned.
3. Timeline: playhead moves monotonically; clips and waveform remain stable; current clip is highlighted.
4. Mouse pointer: moves with eased paths, clicks once, then UI responds; avoid teleporting or repeated random cursor motion.
5. Terminal: commands type at readable speed; output appears in steps; no invented command result unless clearly illustrative.
6. Label reconstructed interfaces as a simulation; never present it as a real app capture.

## Light and transition
- Use light sweeps to reveal a focal element, not as decoration across every cut.
- Use parallax only when depth layers exist.
- Use match cuts or graphic bridges when the subject continues across scenes.
- Check the first and last frame of every transition for leftover glow, clipping and inconsistent geometry.
