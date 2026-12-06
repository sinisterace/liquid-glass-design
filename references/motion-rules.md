# Motion Rules

Motion should make the interface feel soft and physical without drawing attention to the animation system itself.

## Interaction

- Press: scale to 0.982 with a restrained spring, approximately 480 ms and low bounce.
- Hover: scale no more than 1.012 or use a finish-only highlight. Do not combine large movement, rotation, and scaling.
- Fade: approximately 320 ms with the easing curve `cubic-bezier(0.22, 1, 0.36, 1)`.
- Layout: approximately 780 ms with very low bounce. Preserve text size and avoid stretching content during morphs.

## Hierarchy

Animate the property that explains the change. Use opacity for appearance, position for navigation, and layout transforms for spatial reorganization. Avoid running several competing transforms on the same element.

For sequential reveals, use a short stagger and a clear reading order. Keep the focal content stable while secondary surfaces settle around it.

## Material Effects

Animate highlights and background finishes gently. Avoid constant sweeping glare on every card. A single slow highlight on an active control is enough.

Background waves or particles should remain subordinate. Pause decorative movement when it interferes with reading, and honor reduced-motion preferences.

## Video

Use slow, intentional camera movement and stable subject geometry. Avoid sudden zooms, elastic text, or rapid changes in blur. Hold the final composition long enough for the viewer to read it.

Always provide a reduced-motion or static alternative for functional interfaces.
