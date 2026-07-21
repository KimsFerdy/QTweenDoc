# QuickTween

*A lightweight, code-driven tweening library for Unreal Engine 5 - inspired by Unity's LeanTween. One node, one working animation, zero `Tick` events, zero Widget Animation tracks.*

![Hero GIF placeholder](images/hero.gif)

---

## What this is

Drop a node, wire `Value` into whatever you want, hit play. That's the whole workflow - for UMG widgets, Actors, and standalone values alike. No Timeline assets, no manual Tick logic to maintain, no Sequencer dependency.

```
Tween Widget Opacity(Target, To: 1.0, Duration: 0.3, Ease: EaseOutQuad)
```

25 nodes across four tiers - core value tweens, Actor/Widget shortcuts, effect presets (Shake, Pop, Pulse, Punch, Typewriter, Counter), and control utilities (Stop/Pause/Resume) - all built on one pooled, zero-per-tween-`Tick` subsystem.

## Where to look

| Doc                   | What's in it                                                                                                                                        |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| [README](../README.md) | The living design doc - philosophy, full node anatomy, easing list, architecture, release waves. Start here for*why* things work the way they do. |

## Gallery

![1784650364878](image/README/1784650364878.png)

## Videos

The full "how to use" series lives on [www.youtube.com/@kimscode](https://www.youtube.com/@kimscode). Five videos: your first tween, animating UMG without a Widget Animation track, gameplay juice (Shake/Punch/Pop), a Unity-dev's guide comparing this to DOTween/LeanTween, and a full mobile HUD build in one sitting.
