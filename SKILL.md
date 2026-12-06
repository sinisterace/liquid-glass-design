---
name: liquid-glass-design
description: Use when creating, reviewing, or restyling interfaces, icons, presentations, diagrams, storyboards, or AI-generated videos that need a restrained liquid-glass visual language with light and dark themes, serif display type, sans-serif body text, layered translucent surfaces, and soft physical motion.
---

# Liquid Glass Design

Create original artifacts in a coherent liquid-glass language. Adapt the composition to the requested medium instead of copying a dashboard layout onto every output.

## Start Here

1. Read [references/design-tokens.json](references/design-tokens.json) for semantic color, typography, geometry, and motion values.
2. Read [references/visual-rules.md](references/visual-rules.md) before any visual task.
3. Load only the medium-specific guidance that applies:
   - Read [references/icon-guide.md](references/icon-guide.md) for icons, symbols, logos, and small illustrations.
   - Read [references/motion-rules.md](references/motion-rules.md) for interaction, animation, and transitions.
   - Read [references/hyperframe-guide.md](references/hyperframe-guide.md) for Hyperframe prompts, AI video, motion graphics, and storyboards.
   - Read [examples/prompts.md](examples/prompts.md) when adapting the language to a new request.
4. Use [styles.css](styles.css) as an optional framework-neutral web starting point, not as a requirement for non-web artifacts.
5. Review the result with [references/review-checklist.md](references/review-checklist.md).

## Preserve These Invariants

- Build depth with a restrained ambient background, translucent material, edge highlights, and soft shadows. Do not substitute flat cards or generic neon glassmorphism.
- Use Source Serif 4 or a comparable editorial serif for major display titles. Use Montserrat or a comparable geometric sans-serif for body copy, controls, labels, and metrics.
- Treat light mode as the default and dark mode as a complete semantic theme, not an inverted filter.
- Keep decoration quiet. Do not add sparkles, arbitrary AI motifs, luminous rainbow gradients, excessive glow, or ornamental noise.
- Use motion to communicate response, hierarchy, or spatial change. Keep presses restrained and layout transitions nearly critically damped.
- Make small icons readable before making them glassy. Use simple silhouettes and reserve translucent material for larger containers.
- Create original compositions and neutral content. Do not invent customer names, company metrics, brand affiliations, or product claims.

## Adapt By Medium

### Interfaces

Prioritize hierarchy and legibility. Use a small number of large glass surfaces, clear spacing, and meaningful data visualization. Keep interactive controls pill-shaped when appropriate, but do not make every container a pill.

### Icons And Symbols

Start with a geometric silhouette on a consistent grid. Test at the smallest intended size before adding highlights, translucency, or texture. Do not place detailed glass effects inside small glyphs.

### Video And Motion Graphics

Treat glass as a physical material in a scene: define the environment, camera, light, surface, subject, and motion separately. Favor slow parallax, controlled highlights, and stable typography. Keep text out of generative image prompts when it must remain exact; add it in post-production.

### Presentations And Documents

Use generous margins, editorial titles, large figures, and restrained glass panels. Do not shrink an interface screenshot to fit a slide or overload a page with translucent layers.

## Review Before Delivery

Render or inspect the artifact at its intended final size. Check contrast in both themes when both are supplied, verify small-text readability, remove clipping and accidental overlaps, and compare the result against the reference images. Explain any medium-specific adaptation that cannot preserve a rule literally.
