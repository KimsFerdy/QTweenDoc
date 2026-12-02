# With UMGToolkit

![With UMGToolkit](../docs-assets/recipe-umgtoolkit.gif)

UMGToolkit's widgets fire events but never animate themselves. QuickTween is built to fill that gap.

## Notification Feed

Bind **On Notification Added**: get the toast's slot index, set its render translation off screen, then **Tween Widget Position** back to `0, 0`.

Bind **On Notification Dismissed**: **Tween Widget Opacity** to `0`, then call **Remove Notification** on **On Complete**.

## Radial Menu Highlight

On **On Wedge Hovered**: **Tween Widget Scale** on **Get Wedge Widget** to `1.15`. On **On Wedge Unhovered**, back to `1`.

## Toggle Switch

When it changes, tween **Set Knob Position Normalized** with **Tween Float To** from On Update for a smooth slide.
