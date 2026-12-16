# Engine selection

| Engine | License | Best use | Constraints |
|---|---|---|---|
| Pillow + libraqm + FFmpeg | Pillow HPND; FFmpeg build may be LGPL/GPL | Lightweight deterministic 2D renderer and CI demo | Not a full scene graph, browser or 3D engine |
| Motion Canvas | MIT | Vector motion graphics, generator-based timeline, voice synchronization | TypeScript and browser render toolchain |
| HyperFrames | Apache-2.0 | Agent-authored HTML/CSS/JS scenes, UI simulation and deterministic MP4 | Browser/Node dependencies |
| Remotion | Proprietary Remotion License; source available | React-based programmatic video | Free tier is eligibility-limited; not OSI open source |
| Blender | GPL-3.0-or-later | Real 3D scenes, lighting, camera and physically based animation | Heavier renders and asset pipeline |

Choose the smallest engine that satisfies the creative brief. For realistic 3D, use Blender rather than implying that a 2D parallax effect is 3D. For animated software interfaces, prefer a browser renderer or Motion Canvas. Keep all external asset licenses separate from engine licenses.
