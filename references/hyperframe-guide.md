# Hyperframe And AI Video Guide

Use this reference to write tool-neutral prompts for Hyperframe or another video generator. The generator supplies motion; the design system supplies material, lighting, pacing, and art direction.

This is an art-direction template, not a verified Hyperframe API or editor integration. Adapt it to the target tool's supported input format and controls; duration and camera instructions express creative intent rather than guaranteed output behavior.

## Prompt Structure

Describe these elements in order:

1. **Purpose and format**: duration, aspect ratio, intended use, and focal message.
2. **Scene**: a restrained ambient environment with one primary glass object.
3. **Material**: translucent frost, thin edge highlight, soft refraction, controlled opacity.
4. **Lighting**: broad diffused light, subtle specular movement, no neon bloom.
5. **Palette**: use semantic colors from `design-tokens.json` and name the light or dark theme.
6. **Camera**: lens feel, distance, slow parallax or dolly, and final framing.
7. **Motion**: one primary action with near-critically-damped settling.
8. **Exclusions**: no sparkles, no rainbow gradients, no warped typography, no extra objects, no aggressive camera shake.

## Reusable Prompt

> Create a [duration]-second [aspect-ratio] motion piece showing [subject] inside a restrained liquid-glass environment. Use a [light/dark] slate ambient background with soft blue-green depth, translucent frosted surfaces, thin diffused edge highlights, and broad soft shadows. Light the scene with large diffused sources so highlights move gently across the glass. The camera performs a slow [dolly/parallax/orbit] and settles on [final composition]. Motion is calm, physical, and nearly critically damped. Preserve simple geometry and generous negative space. No sparkles, neon bloom, rainbow gradients, warped text, extra logos, or rapid camera movement.

## Typography And Logos

Do not ask a video generator to render exact typography, numbers, or logos when accuracy matters. Generate the background and object motion, then add vector text and approved artwork during editing. Keep a clean area in the final frame for overlays.

## Storyboard Pattern

- **0–2 seconds**: reveal the environment and primary silhouette.
- **2–5 seconds**: introduce the glass surface and one controlled highlight movement.
- **5–8 seconds**: settle into the final composition and hold for reading.

Adjust timing to the deliverable, but preserve the progression from environment to material to message.

## Review

Inspect the first frame, middle frame, and final frame. Reject outputs with melting edges, unstable object counts, flickering text, excessive reflections, or a background that competes with the subject.
