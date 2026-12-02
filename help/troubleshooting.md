# Troubleshooting

## My next node runs too early

You wired it from the first, unnamed pin, which fires straight away. Use **On Complete**. See [Core Concepts](../getting-started/core-concepts.md).

## The editor froze or memory exploded

A tween is being started from an **On Update** pin, so a new one starts every frame. Move it to On Complete or the unnamed pin.

## My shake or pop keeps growing

Turn on **Single Capture**. Without it, retriggering starts from the already-moved value.

## Nothing happens on my widget

Check the Target is valid and visible. Position, scale and rotation use the render transform, so the widget must be on screen to see it.

## My UI stops animating when I pause

Turn on **Use Real Time**.

## On Complete never fires

Either the target was destroyed (tweens on destroyed targets stop quietly), the tween was replaced by a newer one on the same property, or it loops forever (Loop Count 0).

## Opacity flashes above 1

You're using Back or Elastic ease, which overshoot. Use Ease Out Quad for opacity and color.
