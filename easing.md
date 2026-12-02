# Easing

**30 motion curves from one dropdown, plus your own curve if you need it.**

![Easing](docs-assets/ease-chart.gif)

## Picking One

* **UI appearing:** Ease Out Quad or Ease Out Cubic. Fast start, soft landing.
* **UI leaving:** Ease In Quad. Soft start, quick exit.
* **Buttons and pops:** Ease Out Back. A small overshoot feels springy.
* **Something heavy landing:** Ease Out Bounce.
* **Loops and breathing:** Ease In Out Sine.
* **Progress bars:** Linear.

## Overshoot Warning

Back and Elastic go past the end value before settling. That looks great on position and scale, but on opacity or color it can briefly go above 1 or below 0. Use a non-overshooting ease for those.

## All Eases

| Value | What it does |
| --- | --- |
| `Linear` | Constant speed. Robotic, good for progress bars and scrolling. |
| `EaseInSine` | Starts slow, ends fast. Gentle. |
| `EaseOutSine` | Starts fast, ends slow. Gentle. |
| `EaseInOutSine` | Slow at both ends. Gentle. |
| `EaseInQuad` | Starts slow, ends fast. Soft. |
| `EaseOutQuad` | Starts fast, ends slow. Soft. **The default.** Good for almost all UI. |
| `EaseInOutQuad` | Slow at both ends. Soft. |
| `EaseInCubic` | Starts slow, ends fast. Medium. |
| `EaseOutCubic` | Starts fast, ends slow. Medium. |
| `EaseInOutCubic` | Slow at both ends. Medium. |
| `EaseInQuart` | Starts slow, ends fast. Strong. |
| `EaseOutQuart` | Starts fast, ends slow. Strong. |
| `EaseInOutQuart` | Slow at both ends. Strong. |
| `EaseInQuint` | Starts slow, ends fast. Very strong. |
| `EaseOutQuint` | Starts fast, ends slow. Very strong. |
| `EaseInOutQuint` | Slow at both ends. Very strong. |
| `EaseInExpo` | Starts slow, ends fast. Sharpest. |
| `EaseOutExpo` | Starts fast, ends slow. Sharpest. |
| `EaseInOutExpo` | Slow at both ends. Sharpest. |
| `EaseInCirc` | Starts slow, ends fast. Sudden. |
| `EaseOutCirc` | Starts fast, ends slow. Sudden. |
| `EaseInOutCirc` | Slow at both ends. Sudden. |
| `EaseInBack` | Starts slow, ends fast. Overshoots a little. |
| `EaseOutBack` | Starts fast, ends slow. Overshoots a little. |
| `EaseInOutBack` | Slow at both ends. Overshoots a little. |
| `EaseInElastic` | Starts slow, ends fast. Springs past and wobbles. |
| `EaseOutElastic` | Starts fast, ends slow. Springs past and wobbles. |
| `EaseInOutElastic` | Slow at both ends. Springs past and wobbles. |
| `EaseInBounce` | Starts slow, ends fast. Bounces. |
| `EaseOutBounce` | Starts fast, ends slow. Bounces. |
| `EaseInOutBounce` | Slow at both ends. Bounces. |
| `CustomCurve` | Uses the node's Custom Curve asset. Falls back to Linear if none is set. |

## Your Own Curve

Set Ease to **Custom Curve** and plug a **Curve Float** asset into the node's **Custom Curve** pin. Time and value both go 0 to 1. If the pin is empty, it falls back to Linear.
