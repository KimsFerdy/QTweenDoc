# Button Hover & Click

![Button Hover & Click](../docs-assets/recipe-button.gif)

## Hover

On the button's **On Hovered**: **Tween Widget Scale** to `1.08, 1.08`, Duration `0.15`, Ease Out Quad.

On **On Unhovered**: **Tween Widget Scale** back to `1, 1`.

Since a new tween on the same property replaces the old one, moving the mouse in and out fast never stutters.

## Click

On **On Clicked**: **Pop Widget**, Peak Scale Multiplier `1.15`, Duration `0.2`, with **Single Capture** on.
