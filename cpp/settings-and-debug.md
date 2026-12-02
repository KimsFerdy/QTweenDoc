# Settings & Debug

![Settings & Debug](../docs-assets/debug-overlay.png)

## Project Settings

**Project Settings > Game > QuickTween**:

| Setting | What it does |
| --- | --- |
| **Initial Pool Size** | How many tween slots to reserve up front. Raise it if you run hundreds of tweens at once. |
| **Debug Overlay Enabled By Default** | Show the debug overlay without typing the command. |

## Console Commands

| Command | What it does |
| --- | --- |
| `Tween.Debug 1` | Shows active tween count, pool size and time per tick on screen. `0` hides it. |
| `Tween.StopAll` | Stops every tween in the world. |

## Performance

All tweens run from one tick in a single subsystem, stored as structs in a pooled array. There's no per-tween object or per-tween tick. If the count ever passes 10,000 in a development build, you'll get a warning, which almost always means a tween is being started from an On Update pin.
