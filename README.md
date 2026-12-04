# QuickTween

**One node, one working animation. Tween widgets, actors, components, materials and plain values from Blueprint, with no Timeline assets and no Tick.**

![QuickTween](docs-assets/hero.gif)

Animating something small in Unreal usually means a Timeline asset, a curve, and a Tick or Update event to wire it in. Do that fifty times and your Blueprints are mostly animation plumbing.

QuickTween is 66 nodes that each do one animation in one node. Fade a widget, slide a door, shake the camera target, roll up a score, flicker a light. You pick a node, set where it goes and how long it takes, and it runs.

## What You Can Animate

| Page | What's on it |
| --- | --- |
| [Values](nodes/values.md) | Float, Integer, Vector, Vector 2D, Color, Rotator, Transform, Bezier curves |
| [Wave, Random & Flicker](nodes/wave-random-flicker.md) | Stock-price wanders, plain noise, broken-light flicker |
| [Actors](nodes/actors.md) | Location, rotation, scale, location + rotation together |
| [Components](nodes/components.md) | The same, for a weapon mesh or turret barrel on an actor |
| [Widgets](nodes/widgets.md) | Position, rotation, scale, opacity |
| [Paths](nodes/paths.md) | Bezier arcs, splines, orbits, spirals, magnet pulls, bounces |
| [Effects](nodes/effects.md) | Shake, Punch, Pop, Pulse |
| [Text & Card Effects](nodes/ui-effects.md) | Typewriter text, number counter, card flip |
| [Materials](nodes/materials.md) | Scalar and vector material parameters |
| [Control](nodes/control.md) | Stop, pause, resume, check progress |

Full list: [All Nodes](reference/all-nodes.md).

**Free or Pro?** Every node picture carries a badge. **FREE** nodes come with **[QuickTween Lite](https://www.fab.com/listings/ad0e89d7-eba7-4f9d-9fba-76c9f4cb0c20)**, the free edition. **PREMIUM** nodes need the full **QuickTween**. Lite and the full version use the same node names, so when you upgrade, your Blueprints keep working. Remove Lite first, the two can't be installed side by side.

## How It Works

* **One node, one animation.** No setup, no tween object to create first.
* **Every node has the same pins.** To, Duration, Ease, Delay. Learn one node and you know all of them.
* **30 eases built in.** Pick from a dropdown, no curve assets.
* **Safe by default.** If the actor or widget gets destroyed, its tween stops quietly. No errors, no crashes.
* **Fast.** Every tween runs from one central tick with pooled memory. A tween is a small struct, not an object.
* **Blueprint and C++.** Every node has a C++ example in these docs.

## Where to Start

New here? [Installation](getting-started/installation.md), then [Your First Tween](getting-started/first-tween.md). Two minutes.

Then read [Core Concepts](getting-started/core-concepts.md). It's short, and it explains the one thing everyone gets wrong: the unnamed exec pin.

## Supported Engines

Unreal Engine 5.2 and up. Windows, Mac, Linux, Android and iOS.

## Support

Questions or bugs: [GitHub issues](https://github.com/KimsFerdy/QTweenDoc/issues). Video tutorials: [youtube.com/@kimscode](https://www.youtube.com/@kimscode).
