# Menu Slide-In

![Menu Slide-In](../docs-assets/recipe-menu.gif)

## Setup

Set the panel's **Render Opacity** to `0` and its render translation to `-400, 0` in the Designer.

## Open

On Construct, run two nodes at once (wire the second from the first one's unnamed pin):

* **Tween Widget Position** to `0, 0`, Duration `0.35`, Ease Out Cubic.
* **Tween Widget Opacity** to `1`, Duration `0.25`.

Turn on **Use Real Time** on both if this is a pause menu.

## Stagger the Buttons

For each button, a **Pop Widget** with Delay `0.1`, `0.15`, `0.2` and so on. They pop in one after another.

## Close

**Tween Widget Position** to `-400, 0` with Ease In Quad, then **Remove from Parent** on **On Complete**.
