# Control

**Stop, pause, resume and check running tweens.**

These are plain functions, not async nodes, so they run immediately. Most take the **Handle** you get from any tween's output pins.

## Functions

| Function | Returns | What it does |
| --- | --- | --- |
| **Stop Tween**(Tween Handle Handle) | Boolean | Stops one tween right where it is. On Complete doesn't fire. |
| **Stop All Tweens On Actor**(Actor Target) |  | Stops every tween running on this actor. |
| **Stop All Tweens On Widget**(Widget Target) |  | Stops every tween running on this widget. |
| **Stop All Tweens**() |  | Stops every tween in the world. Handy before a game-over screen. |
| **Pause Tween**(Tween Handle Handle) | Boolean | Freezes a tween where it is. |
| **Resume Tween**(Tween Handle Handle) | Boolean | Continues a paused tween. |
| **Is Tween Active**(Tween Handle Handle) | Boolean | True while the tween is running or paused. |
| **Get Tween Progress**(Tween Handle Handle) | Float | How far along it is, 0 to 1. |

## Example

Store the Handle from **On Started** in a variable. Later, on a button press, call **Pause Tween** with it, and **Resume Tween** to continue. **Get Tween Progress** tells you how far along it is.
