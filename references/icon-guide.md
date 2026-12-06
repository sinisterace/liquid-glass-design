# Icon Guide

Create icons that remain recognizable at 16–24 px before adapting them to larger illustrations.

## Construction

- Use a 24 × 24 grid with a 2 px optical margin.
- Use a consistent 1.75 px stroke, rounded caps, and restrained corner radii.
- Prefer one strong silhouette and one internal detail over many small fragments.
- Align curves and terminals optically, not only mathematically.
- Keep metaphors familiar: layers for data, a compass for discovery, a shield for protection, a waveform for activity.

## Color And Material

Use current ink color for the glyph. A muted fill or one accent may support meaning, but do not use gradients as decoration.

For icons larger than 48 px, a glass container may add depth. Keep the glyph itself mostly solid. At small sizes, remove the container rather than shrinking the entire effect.

## Originality

Draw original geometric symbols. Do not imitate an existing product logo or generate a replacement brand mark without authorization.

## SVG Delivery

Export each glyph with `viewBox="0 0 24 24"`, `fill="none"`, `stroke="currentColor"`, `stroke-width="1.75"`, `stroke-linecap="round"`, and `stroke-linejoin="round"`, except where an intentional solid detail requires a fill. Scale strokes with the viewBox by default and document any size-specific optical variants. Avoid embedded raster images and external dependencies. For decorative inline use, apply `aria-hidden="true"`; for meaningful standalone use, supply an accessible name.

## Included Starting Points

Six original SVGs in `assets/icons/` demonstrate the construction rules: Home, Library, Activity, Security, Settings, and Export. Use them directly or as geometric references for a new family.

## Required Checks

Test the icon at 16, 24, 48, and 96 px. Verify it in light and dark themes, at low contrast, and without color. Remove details that disappear at the smallest size.

For an icon family, compare all icons together and correct differences in optical weight, padding, and visual center.
