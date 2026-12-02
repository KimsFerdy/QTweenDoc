# Core Concepts

![Core Concepts](../docs-assets/node-anatomy.png)

Every QuickTween node works the same way. Learn this page once and every node makes sense.

![On Complete vs the unnamed pin](../docs-assets/chaining.gif)

## The Input Pins

Every node has these:

| Pin | What it does |
| --- | --- |
| **To** | Where it ends up. |
| **Duration** | Seconds. Default 0.5. |
| **Ease** | The motion curve, default Ease Out Quad. See [Easing](../easing.md). |
| **Delay** | Seconds to wait first. |
| **Use Real Time** | Keeps running while the game is paused or in slow motion. |
| **Loop Mode / Loop Count** | Once, Loop or PingPong, and how many times. 0 = forever. |

Value nodes also have **From**. Actor, widget and component nodes don't: they start from wherever the thing is right now.

Pins marked *advanced* are hidden under the node's little arrow. Click it to see them.

## The Output Pins

| Pin | Fires |
| --- | --- |
| *(unnamed, first)* | **Immediately.** Same frame the tween starts. |
| **On Started** | Immediately, with the start value. |
| **On Update** | Every frame while it runs, with the current value. |
| **On Complete** | Once, at the end, with the exact end value. |
| **On Loop** | At the end of each loop except the last. |

Every output gives you a **Handle** (to stop or pause this tween later) and the current **Value**.

## The Unnamed Pin Fires Straight Away

This is the one that trips everyone up.

The first exec pin on every node has no name. It's Unreal's own async-node pin, and it fires **the moment the tween starts**, not when it ends.

| You want | Wire |
| --- | --- |
| B after A ends | A's **On Complete** to B |
| B at the same time as A | A's unnamed pin to B |
| A gap before B | B's **Delay** pin |
| Something that follows A exactly | A's **On Update**, using its **Value** |

## Never Start a Tween From On Update

On Update fires every frame. A tween node wired to it starts a new tween every frame, and they pile up. Wire a node's On Update back into itself and the editor will run out of memory. If you need a value to follow another tween, *set* it from On Update; don't start a new tween there.

## A New Tween Replaces the Old One

Start a tween on something that's already animating the same property, and the old one stops. The new one starts from the current position, so there's no jump. That covers effects too: Shake Actor and Tween Actor Location both move the actor's location, so starting one stops the other.

## Destroyed Targets Are Safe

If the actor or widget is destroyed mid-tween, the tween is removed quietly. On Complete doesn't fire, so don't put cleanup that *must* run there.

## Handles

Every output gives you a **Handle**. Keep it in a variable if you want to [stop, pause or resume](../nodes/control.md) that tween later. You can ignore it otherwise.

## Stepped Ticks

Value nodes have a **Tick Mode** pin. **Smooth** glides every frame. **Stepped** jumps in a set number of steps (**Iterations**) and fires **On Step** at each one. Use Stepped for anything that should click: a dial, a slot reel, a countdown with a beep.
