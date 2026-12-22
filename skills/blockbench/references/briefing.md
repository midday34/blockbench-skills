# Briefing before a build

First inspect the supplied views, current asset and approved project decisions. Identify what each reference controls (shape, material, palette or scale). Distinguish the subject of an image from its intended use. A prop could be a Java item, part of a creature rig or a standalone model.

## One round of decisions

Ask only about unresolved design decisions and review frequency. Bundle related questions, usually two to four, in the user's language. Offer a recommendation with a short reason and allow a custom answer. While awaiting answers continue only independent inspection. Silence does not select a default. When the user delegates choices, choose reasonable values and state them.

- **Use and output.** Target runtime and relevant version, editable source, requested exports, geometry only or painted, existing variant or new copy if ambiguous. Do not ask for packaging details for source-only work.
- **Scale and viewing context.** Ask for a physical span or comparison when missing. Offer dimensions in model units and game scale. Texel density sets sampling, not object length. For low-poly work include the cube budget below in the same round.
- **Low-poly budget.** Estimate cubes per assembly from silhouettes, openings, articulation and visible depth. Offer a recommended total range and a leaner or richer alternative with the visible tradeoff. Ask the user to select a range or delegate the choice before building unless already settled. Allow a custom value. Combine with detail choices when useful. Treat a range as guidance and an explicit ceiling as binding. Avoid fixed ranges across assets and do not spend spare cubes just to reach a minimum.
- **Detail and density.** For textured builds settle physical texels per model unit before modeling. Distinguish an approximate target, an exact requirement and a hard maximum on each face axis. Use explicit project decisions directly. If only a style guideline exists, offer it as the recommended option with a short explanation. Ask once in this round when unresolved, even if review will be autonomous. When delegated, state the chosen density. Explain which shape features will stay in geometry and what will be painted. Beyond the low-poly budget, ask about the split only if ambiguous. For geometry-only work skip density unless it constrains later use.
- **Appearance.** Resolve conflicting references, indispensable features, style, materials and intended glow. Infer obvious colors from a clear reference. Ask about competing interpretations that affect the result.
- **Interaction.** For items establish grip and display views. For mechanisms identify moving assemblies, supports and clearances. For creatures establish posture, rig, attachments and requested actions. For bosses clarify phases, player cues and fixed contact times when they affect the model. Leave unspecified server behavior outside scope.

Example for an illustrated low-poly prop with known texel density but no runtime or size: ask where it will be used and how long it should appear relative to the player. Suggest a plausible span tied to the grip. Do not silently enlarge it to fit engraving.

Summarize in a few lines: intended use and file, scale and orientation, visual priorities, applicable cube budget, detail split, applicable density and its meaning, motion or display needs, deliverables and review points. Separate confirmed facts from chosen defaults. Proceed without another approval round once the brief is resolved.

## Review frequency

For new models and substantial redesigns ask once in the initial round, even if this is the only question. Ask in the user's language how often they want to review the work. Offer these three choices with their descriptions, recommended first. Wait for the selection before building. Skip this question for focused edits, audits or an existing decision for this task, including custom checkpoints or a request to work without interruptions. If the user delegates the mode itself, choose collaborative and say so. Delegating artistic choices alone leaves the mode open.

- Collaborative (recommended): pause after silhouette, detailed geometry and base colors where requested work includes those stages.
- Autonomous: resolve blocking questions up front, then finish without intermediate approvals. Respect explicit delegation of design choices.
- Step by step: pause after each applicable stage. For a clip family, agree on a representative action before repeating it.

Include the chosen mode in the brief. Apply later changes immediately to remaining stages without repeating intake. Keep internal checks in all modes.

At a checkpoint show the user a view they can see, such as the live tab or a requested preview. State what to judge and what remains provisional. Use available question controls when appropriate. Resume at the reviewed stage after feedback. Do not silently advance on a progress message. Skip redundant pauses when the user explicitly combines or waives them.
