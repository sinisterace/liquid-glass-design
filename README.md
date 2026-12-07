# Liquid Glass Design

A reusable, AI-ready design reference for creating interfaces, icons, presentations, diagrams, and motion pieces in a restrained liquid-glass visual language.

The package is organized as a Claude Skill, but its Markdown rules, JSON tokens, CSS variables, and reference images are tool-neutral. It teaches a visual language rather than distributing a specific application.

## Glass UI Close-Ups

Captured from a working real-estate dashboard in anonymized demo mode. Names and branding are fictional; these images illustrate the material, typography, and hierarchy—not a bundled application.

### Frosted Controls

![Close-up of translucent pill controls with bright edge reflections and soft shadows](assets/images/glass-controls-light.png)

Rounded edges, layered reflections, and restrained shadows give small controls a tactile glass finish.

### Light Glass Surfaces

![Budget chart on a pale frosted panel with the residential background visible through the lower edge](assets/images/glass-budget-light.png)

A fine perimeter highlight and translucent surface separate the chart from the scene without hiding the background.

### The Same Material, Two Themes

| Light | Dark |
| --- | --- |
| ![Light-theme spending panel with a monochrome ring chart](assets/images/glass-spending-light.png) | ![Dark-theme spending panel with silver chart segments](assets/images/glass-spending-dark.png) |

The layout stays consistent while surface depth, chart contrast, and text tones adapt to the theme.

### Dark Glass & Accent Color

![Dark frosted evidence panel with a mint metric, comparison bars, and a reflective action control](assets/images/glass-evidence-dark.png)

A single mint accent focuses the metric; the surrounding panel and action remain quiet and translucent.

## What Is Included

- `SKILL.md` — retrieval description and concise instructions for an AI agent.
- `references/` — semantic tokens plus visual, icon, motion, video, and review guidance.
- `assets/images/` — original neutral examples in light and dark themes.
- `assets/icons/` — six original, reusable SVG icons using the documented grid.
- `examples/prompts.md` — adaptable requests for several artifact types.
- `examples/standalone.html` — a working browser example with a theme toggle.
- `styles.css` — optional framework-neutral web tokens and material primitives.
- `scripts/validate_reference.py` — dependency-free package validation.
- `VALIDATION.md` — completed checks, independent review scope, and known test limits.
- `LICENSE` — MIT license for reuse, modification, and distribution.

Dashboard numbers and charts are fictional layout demonstrations, not claims about package contents or examples of production-ready data visualization.

## Use With Claude

Extract the ZIP first. For a one-off conversation, attach `SKILL.md`, the relevant reference files, and the example images. For repeated use, add the extracted files to a Claude Project's knowledge. For Claude Code, copy the extracted `liquid-glass-design` directory into `.claude/skills/` so its relative references remain intact.

Example:

> Use Liquid Glass Design to create an original icon family for a document workspace. Follow the icon guide, supply SVGs, and show a contact sheet at 16, 24, 48, and 96 px in both themes.

For video generation, ask Claude to read `references/hyperframe-guide.md` and adapt its reusable prompt to the scene, duration, and aspect ratio you need.

## Use With Another AI Tool

Provide `SKILL.md`, the relevant reference files, and the example images. The other files are optional. Written rules and visual examples work together; do not rely on CSS alone to communicate the intended style.

## Use In Code

Load Source Serif 4 and Montserrat in the host document, then include `styles.css`. Apply `liquid-glass-page` to the page wrapper or `<body>`, `liquid-glass` to surfaces, `liquid-glass-button` to controls, and `liquid-glass-title` to display headings. Set `data-theme="dark"` or the `dark` class on the root `<html>` element for dark mode. Layout, spacing, surface padding, and responsive behavior remain the host page's responsibility.

Font files are not included. Load them through a font provider or self-hosted `@font-face` declarations; without them, Georgia and Arial fallbacks change the appearance. OKLCH colors and backdrop filtering require a suitable modern browser. An opaque material fallback is supplied when backdrop filtering is unavailable.

`design-tokens.json` is a package-specific reference format, not a validated interchange format for design-token tooling. `styles.css` contains web adaptations, including a dark-theme shadow override and eased interaction motion that approximates the reference spring. When references differ, use this precedence: task requirements, medium-specific rules, semantic tokens, then reference images. The stylesheet is an optional implementation starting point.

## Validate

From the extracted directory, run:

```bash
python3 scripts/validate_reference.py
```

Validation checks required files, selected token fields, skill frontmatter, inline local Markdown file targets, PNG headers and minimum dimensions/file sizes, SVG structure, CSS smoke checks, and selected local-path or placeholder markers. It does not fully decode images, validate the token schema, verify external URLs or anchors, test browser rendering, or establish that all copy is public-safe. Review copy and rendered outputs manually.

## Publish To GitHub

Create an empty repository, copy the contents of the extracted `liquid-glass-design` directory to the repository root, and commit the files. Do not nest the files inside a second `liquid-glass-design` folder unless you want the skill to be a subdirectory of a larger repository.

Suggested repository description:

> An AI-ready liquid-glass design language for interfaces, icons, presentations, and motion, with semantic tokens, reference images, and a reusable Claude Skill.

## License

MIT. See `LICENSE`.
