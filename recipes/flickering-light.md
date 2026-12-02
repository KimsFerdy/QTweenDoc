# Flickering Light

![Flickering Light](../docs-assets/recipe-flicker.gif)

## Setup

On Begin Play: **Tween Flicker Float**, Base Value = the light's intensity, Duration `10`, Loop Mode Loop, Loop Count `0`.

On **On Update**, **Set Intensity** on the light with the Value.

## Tune It

* **Dropout Chance** `0.1` makes it cut out now and then.
* **Min Step Interval** `0.03` and **Max Step Interval** `0.25` make the rhythm feel random.
* For a colored neon sign, use **Tween Flicker Color** and set the light color instead.
