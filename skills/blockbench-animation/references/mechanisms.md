# Interactive mechanisms

Sketch physical assemblies before assigning tracks. Rotate a segmented hoop as one unit around its central bearing. Put independently spinning parts on separate pivots. Separate a floating body from a fixed mount. Check eccentric axes from above and in profile.

Map each reusable action to a clip. Combine consecutive phases when nothing can branch, interrupt or reuse them independently. Split an indefinite hold away from its entry and exit. Keep rigid frames at unit scale unless the approved effect changes their size. Check inherited scale in world space.

| Tick from clip start | Visible change | Affected assembly | Next pose |
|---|---|---|---|
| 0 | Background motion continues | Floating body | Windup |
| 16 | Compression ends | Lens | Release |
| 20 | Brightest opening | Lens | Recovery |
| 40 | Neutral local transform | Lens | Loop only |

Record real ticks from the saved clip. On retiming, compare cue positions, overall duration and neighboring samples. Hand off changed markers. For arbitrary start times use [independent layers](../../modelengine-animation/references/layered-motion.md).
