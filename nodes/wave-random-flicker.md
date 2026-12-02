# Wave, Random & Flicker

**Values that wander, jitter or stutter on their own.**

## Wave

![Wave](../docs-assets/wave.gif)

A random walk that keeps drifting back to a resting value, with the odd sudden crash. Looks like a stock price, not a sine wave.

### Tween Wave Float

![Tween Wave Float node](../docs-assets/nodes/tween-wave-float.png)

Mean-reverting random walk between a From/To range around a Base value, with a StabilityChance and an OnCrash event.

**Good for:** a stock/crypto price ticker, a market-sim minigame, a "system stability" HUD readout that wanders and occasionally spikes.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `From` | Float |  | Start value. |
| `To` | Float |  | End value. The tween lands exactly on it, no rounding drift. |
| `Base` | Float |  | The resting value the wave keeps drifting back to. |
| `Stability Chance` | Float | `0.85` | Chance each step stays calm, 0 to 1. Also how hard it pulls back to Base. Low values crash more. |
| `Noise Amount` | Float | `0.1` | How wild each step is, 0 to 1, scaled by the From-To range. |
| `Duration` | Float | `1` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Iterations` | Integer | `8` | How many steps (Stepped tick mode) or random waypoints (wave and random nodes) the tween is split into. |
| `Tick Mode` | Tween Tick Mode | `Smooth` | Smooth glides every frame. Stepped jumps in Iterations steps and fires On Step at each one. |
| `Ease` | Tween Ease | `EaseInOutSine` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Loop` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**, **On Crash**, **On Step**. Each one gives you Handle (Tween Handle), Value (Float).

* **On Loop** fires at the end of each loop except the last one.
* **On Crash** fires when the wave makes a sudden drop.
* **On Step** fires once per step when Tick Mode is Stepped. Use it for clicks and ticks, so a sound plays once per change, not every frame.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleWaveFloatUpdate(FTweenHandle Handle, float Value);
UFUNCTION()
void HandleWaveCrash(FTweenHandle Handle, float Value);

void AMyActor::StartWaveFloatTween()
{
    UAsyncAction_TweenWaveFloat* Action = UAsyncAction_TweenWaveFloat::TweenWaveFloat(
        this, 50.f, 150.f, 100.f, 0.85f, 0.1f, 2.0f, 12, 
        ETweenTickMode::Smooth, ETweenEase::EaseInOutSine);
    Action->OnUpdate.AddDynamic(this, &AMyActor::HandleWaveFloatUpdate);
    Action->OnCrash.AddDynamic(this, &AMyActor::HandleWaveCrash);
    Action->Activate();
}
```

</details>

### Tween Wave Integer

![Tween Wave Integer node](../docs-assets/nodes/tween-wave-integer.png)

Same wander, integer output.

**Good for:** a live player-count ticker, a volatile in-game currency exchange rate, a "hype meter" that should read as a whole number.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `From` | Integer |  | Start value. |
| `To` | Integer |  | End value. The tween lands exactly on it, no rounding drift. |
| `Base` | Integer |  | The resting value the wave keeps drifting back to. |
| `Stability Chance` | Float | `0.85` | Chance each step stays calm, 0 to 1. Also how hard it pulls back to Base. Low values crash more. |
| `Noise Amount` | Float | `0.1` | How wild each step is, 0 to 1, scaled by the From-To range. |
| `Duration` | Float | `1` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Iterations` | Integer | `8` | How many steps (Stepped tick mode) or random waypoints (wave and random nodes) the tween is split into. |
| `Tick Mode` | Tween Tick Mode | `Smooth` | Smooth glides every frame. Stepped jumps in Iterations steps and fires On Step at each one. |
| `Ease` | Tween Ease | `EaseInOutSine` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Loop` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**, **On Crash**, **On Step**. Each one gives you Handle (Tween Handle), Value (Integer).

* **On Loop** fires at the end of each loop except the last one.
* **On Crash** fires when the wave makes a sudden drop.
* **On Step** fires once per step when Tick Mode is Stepped. Use it for clicks and ticks, so a sound plays once per change, not every frame.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleWaveIntUpdate(FTweenHandle Handle, int32 Value);
UFUNCTION()
void HandleWaveIntCrash(FTweenHandle Handle, int32 Value);

void AMyActor::StartWaveIntTween()
{
    UAsyncAction_TweenWaveInt* Action = UAsyncAction_TweenWaveInt::TweenWaveInt(
        this, 10, 90, 50, 0.85f, 0.1f, 2.0f, 12,
        ETweenTickMode::Smooth, ETweenEase::EaseInOutSine);
    Action->OnUpdate.AddDynamic(this, &AMyActor::HandleWaveIntUpdate);
    Action->OnCrash.AddDynamic(this, &AMyActor::HandleWaveIntCrash);
    Action->Activate();
}
```

</details>

## Random

![Random](../docs-assets/random.gif)

Plain jitter between From and To. No drift back, no crash.

### Tween Random Float

![Tween Random Float node](../docs-assets/nodes/tween-random-float.png)

Plain jittering value between From/To - no mean-reversion, no crash event, just noise.

**Good for:** ambient jitter for a procedural animation, noise feeding a shader parameter, a Geiger-counter-style flicker value.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `From` | Float |  | Start value. |
| `To` | Float |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `1` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Iterations` | Integer | `8` | How many steps (Stepped tick mode) or random waypoints (wave and random nodes) the tween is split into. |
| `Tick Mode` | Tween Tick Mode | `Smooth` | Smooth glides every frame. Stepped jumps in Iterations steps and fires On Step at each one. |
| `Ease` | Tween Ease | `EaseInOutSine` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**, **On Step**. Each one gives you Handle (Tween Handle), Value (Float).

* **On Loop** fires at the end of each loop except the last one.
* **On Step** fires once per step when Tick Mode is Stepped. Use it for clicks and ticks, so a sound plays once per change, not every frame.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleRandomFloatUpdate(FTweenHandle Handle, float Value);

void AMyActor::StartRandomFloatTween()
{
    UAsyncAction_TweenRandomFloatTo* Action = UAsyncAction_TweenRandomFloatTo::TweenRandomFloatTo(
        this, 0.f, 1.f, 1.5f, 10, ETweenTickMode::Smooth, ETweenEase::EaseInOutSine);
    Action->OnUpdate.AddDynamic(this, &AMyActor::HandleRandomFloatUpdate);
    Action->Activate();
}
```

</details>

### Tween Random Integer

![Tween Random Integer node](../docs-assets/nodes/tween-random-integer.png)

Same, integer.

**Good for:** a slot-machine-style rolling number before it lands, a randomized damage-number pre-roll.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `From` | Integer |  | Start value. |
| `To` | Integer |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `1` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Iterations` | Integer | `8` | How many steps (Stepped tick mode) or random waypoints (wave and random nodes) the tween is split into. |
| `Tick Mode` | Tween Tick Mode | `Smooth` | Smooth glides every frame. Stepped jumps in Iterations steps and fires On Step at each one. |
| `Ease` | Tween Ease | `EaseInOutSine` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**, **On Step**. Each one gives you Handle (Tween Handle), Value (Integer).

* **On Loop** fires at the end of each loop except the last one.
* **On Step** fires once per step when Tick Mode is Stepped. Use it for clicks and ticks, so a sound plays once per change, not every frame.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleRandomIntUpdate(FTweenHandle Handle, int32 Value);

void AMyActor::StartRandomIntTween()
{
    UAsyncAction_TweenRandomIntTo* Action = UAsyncAction_TweenRandomIntTo::TweenRandomIntTo(
        this, 1, 100, 1.5f, 10, ETweenTickMode::Smooth, ETweenEase::EaseInOutSine);
    Action->OnUpdate.AddDynamic(this, &AMyActor::HandleRandomIntUpdate);
    Action->Activate();
}
```

</details>

## Flicker

![Flicker](../docs-assets/flicker.gif)

Snaps between levels at random moments and sometimes cuts out completely. Made for broken lights and glitching UI.

### Tween Flicker Float

![Tween Flicker Float node](../docs-assets/nodes/tween-flicker-float.png)

Discrete, dropout-capable multiplier flicker - random step intervals, occasional full dropouts to black, not a smooth curve.

**Good for:** a dying light bulb, a broken neon sign, a "signal lost" glitching HUD element.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Base Value` | Float | `1` | The value being flickered. The output is this times the current flicker multiplier. |
| `Min Multiplier` | Float | `0.2` | Dimmest normal flicker level. |
| `Max Multiplier` | Float | `1` | Brightest normal flicker level. |
| `Dropout Chance` | Float | `0.15` | Chance each step cuts out completely, 0 to 1. |
| `Min Step Interval` | Float | `0.05` | Shortest time between flicker changes, in seconds. |
| `Max Step Interval` | Float | `0.2` | Longest time between flicker changes, in seconds. |
| `Duration` | Float | `2` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Loop Mode` | Tween Loop Mode | `Loop` | Once, Loop (restart from the start), or PingPong (go back and forth). |
| `Dropout Multiplier` | Float | `0` | Level during a dropout. 0 is fully off. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Float).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleFlickerUpdate(FTweenHandle Handle, float Value);

// In some UObject-derived class:
UAsyncAction_TweenFlickerFloat* Action = UAsyncAction_TweenFlickerFloat::TweenFlickerFloat(
    this, 1.0f, 0.1f, 1.0f, 0.2f, 0.05f, 0.2f, 3.0f, ETweenLoopMode::Loop);
Action->OnUpdate.AddDynamic(this, &AMyCharacter::HandleFlickerUpdate);
Action->Activate();
```

</details>

### Tween Flicker Integer

![Tween Flicker Integer node](../docs-assets/nodes/tween-flicker-integer.png)

Same stutter, snapped to whole numbers.

**Good for:** a glitching score/counter readout, a malfunctioning digital display prop.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Base Value` | Integer |  | The value being flickered. The output is this times the current flicker multiplier. |
| `Min Multiplier` | Float | `0.2` | Dimmest normal flicker level. |
| `Max Multiplier` | Float | `1` | Brightest normal flicker level. |
| `Dropout Chance` | Float | `0.15` | Chance each step cuts out completely, 0 to 1. |
| `Min Step Interval` | Float | `0.05` | Shortest time between flicker changes, in seconds. |
| `Max Step Interval` | Float | `0.2` | Longest time between flicker changes, in seconds. |
| `Duration` | Float | `2` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Loop Mode` | Tween Loop Mode | `Loop` | Once, Loop (restart from the start), or PingPong (go back and forth). |
| `Dropout Multiplier` | Float | `0` | Level during a dropout. 0 is fully off. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Integer).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleCounterFlicker(FTweenHandle Handle, int32 Value);

// In some UObject-derived class:
UAsyncAction_TweenFlickerInt* Action = UAsyncAction_TweenFlickerInt::TweenFlickerInt(
    this, 100, 0.3f, 1.0f, 0.1f, 0.1f, 0.3f, 2.5f, ETweenLoopMode::Loop);
Action->OnUpdate.AddDynamic(this, &AMyCharacter::HandleCounterFlicker);
Action->Activate();
```

</details>

### Tween Flicker Vector

![Tween Flicker Vector node](../docs-assets/nodes/tween-flicker-vector.png)

Three fully independent flicker channels (X/Y/Z), each on its own random schedule.

**Good for:** a glitching 3D position offset, a malfunctioning drone's jittery hover, a corrupted VFX spawn point.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Base Value` | Vector |  | The value being flickered. The output is this times the current flicker multiplier. |
| `Min Multiplier` | Float | `0.2` | Dimmest normal flicker level. |
| `Max Multiplier` | Float | `1` | Brightest normal flicker level. |
| `Dropout Chance` | Float | `0.15` | Chance each step cuts out completely, 0 to 1. |
| `Min Step Interval` | Float | `0.05` | Shortest time between flicker changes, in seconds. |
| `Max Step Interval` | Float | `0.2` | Longest time between flicker changes, in seconds. |
| `Duration` | Float | `2` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Loop Mode` | Tween Loop Mode | `Loop` | Once, Loop (restart from the start), or PingPong (go back and forth). |
| `Dropout Multiplier` | Float | `0` | Level during a dropout. 0 is fully off. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleVectorFlicker(FTweenHandle Handle, FVector Value);

// In some UObject-derived class:
UAsyncAction_TweenFlickerVector* Action = UAsyncAction_TweenFlickerVector::TweenFlickerVector(
    this, FVector(10.0f, 20.0f, 30.0f), 0.2f, 1.0f, 0.15f, 0.05f, 0.2f, 2.0f, ETweenLoopMode::Loop);
Action->OnUpdate.AddDynamic(this, &AMyCharacter::HandleVectorFlicker);
Action->Activate();
```

</details>

### Tween Flicker Vector2D

![Tween Flicker Vector2D node](../docs-assets/nodes/tween-flicker-vector2d.png)

Same, two independent channels (X/Y).

**Good for:** a glitching UI icon position, a broken screen-space marker.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Base Value` | Vector 2D |  | The value being flickered. The output is this times the current flicker multiplier. |
| `Min Multiplier` | Float | `0.2` | Dimmest normal flicker level. |
| `Max Multiplier` | Float | `1` | Brightest normal flicker level. |
| `Dropout Chance` | Float | `0.15` | Chance each step cuts out completely, 0 to 1. |
| `Min Step Interval` | Float | `0.05` | Shortest time between flicker changes, in seconds. |
| `Max Step Interval` | Float | `0.2` | Longest time between flicker changes, in seconds. |
| `Duration` | Float | `2` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Loop Mode` | Tween Loop Mode | `Loop` | Once, Loop (restart from the start), or PingPong (go back and forth). |
| `Dropout Multiplier` | Float | `0` | Level during a dropout. 0 is fully off. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector 2D).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleVector2DFlicker(FTweenHandle Handle, FVector2D Value);

// In some UObject-derived class:
UAsyncAction_TweenFlickerVector2D* Action = UAsyncAction_TweenFlickerVector2D::TweenFlickerVector2D(
    this, FVector2D(640.0f, 360.0f), 0.3f, 1.0f, 0.2f, 0.08f, 0.25f, 2.0f, ETweenLoopMode::Loop);
Action->OnUpdate.AddDynamic(this, &AMyCharacter::HandleVector2DFlicker);
Action->Activate();
```

</details>

### Tween Flicker Color

![Tween Flicker Color node](../docs-assets/nodes/tween-flicker-color.png)

Four independent flicker channels (R/G/B/A).

**Good for:** a dying neon sign that flickers color as well as brightness, a corrupted hologram, a glitching damage-indicator overlay.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Base Value` | Linear Color |  | The value being flickered. The output is this times the current flicker multiplier. |
| `Min Multiplier` | Float | `0.2` | Dimmest normal flicker level. |
| `Max Multiplier` | Float | `1` | Brightest normal flicker level. |
| `Dropout Chance` | Float | `0.15` | Chance each step cuts out completely, 0 to 1. |
| `Min Step Interval` | Float | `0.05` | Shortest time between flicker changes, in seconds. |
| `Max Step Interval` | Float | `0.2` | Longest time between flicker changes, in seconds. |
| `Duration` | Float | `2` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Loop Mode` | Tween Loop Mode | `Loop` | Once, Loop (restart from the start), or PingPong (go back and forth). |
| `Dropout Multiplier` | Float | `0` | Level during a dropout. 0 is fully off. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Linear Color).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleColorFlicker(FTweenHandle Handle, FLinearColor Value);

// In some UObject-derived class:
UAsyncAction_TweenFlickerColor* Action = UAsyncAction_TweenFlickerColor::TweenFlickerColor(
    this, FLinearColor::Yellow, 0.2f, 1.0f, 0.15f, 0.05f, 0.2f, 2.5f, ETweenLoopMode::Loop);
Action->OnUpdate.AddDynamic(this, &AMyCharacter::HandleColorFlicker);
Action->Activate();
```

</details>

## See Also

* [Flickering Light](../recipes/flickering-light.md)
