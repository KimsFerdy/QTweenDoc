# Values

**Tween any number, vector, color or transform. You decide where the value goes.**

Value nodes don't touch anything themselves. Wire **On Update**'s Value into whatever you want: a material, a light, a camera, a variable. These are the building blocks every other node is made of.

## Basic Values

![Basic Values](../docs-assets/values-float.gif)

### Tween Float To

![Tween Float To node](../docs-assets/nodes/tween-float-to.png)

Generic From/To float interpolation with the full Duration/Ease/Loop contract, no target required.

**Good for:** a loading-bar fill, a camera FOV pull, a fade multiplier you feed into your own material.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `From` | Float |  | Start value. |
| `To` | Float |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Tick Mode` | Tween Tick Mode | `Smooth` | Smooth glides every frame. Stepped jumps in Iterations steps and fires On Step at each one. *(advanced)* |
| `Iterations` | Integer | `10` | How many steps (Stepped tick mode) or random waypoints (wave and random nodes) the tween is split into. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**, **On Step**. Each one gives you Handle (Tween Handle), Value (Float).

* **On Loop** fires at the end of each loop except the last one.
* **On Step** fires once per step when Tick Mode is Stepped. Use it for clicks and ticks, so a sound plays once per change, not every frame.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleFloatUpdate(FTweenHandle Handle, float Value);

void AMyActor::StartFloatTween()
{
    UAsyncAction_TweenFloatTo* Action = UAsyncAction_TweenFloatTo::TweenFloatTo(
        this, 0.f, 1.f, 0.5f, ETweenEase::EaseOutQuad);
    Action->OnUpdate.AddDynamic(this, &AMyActor::HandleFloatUpdate);
    Action->Activate();
}
```

</details>

### Tween Integer To

![Tween Integer To node](../docs-assets/nodes/tween-integer-to.png)

Same as Float To but stays a real integer the whole way through, not a float you round yourself.

**Good for:** a score counter, an ammo count ticking down, a wave/round number stepping up.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `From` | Integer |  | Start value. |
| `To` | Integer |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Tick Mode` | Tween Tick Mode | `Smooth` | Smooth glides every frame. Stepped jumps in Iterations steps and fires On Step at each one. *(advanced)* |
| `Iterations` | Integer | `10` | How many steps (Stepped tick mode) or random waypoints (wave and random nodes) the tween is split into. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**, **On Step**. Each one gives you Handle (Tween Handle), Value (Integer).

* **On Loop** fires at the end of each loop except the last one.
* **On Step** fires once per step when Tick Mode is Stepped. Use it for clicks and ticks, so a sound plays once per change, not every frame.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleCounterUpdate(FTweenHandle Handle, int32 Value);

void AMyActor::StartIntTween()
{
    UAsyncAction_TweenIntTo* Action = UAsyncAction_TweenIntTo::TweenIntTo(
        this, 0, 100, 1.0f, ETweenEase::EaseOutQuad);
    Action->OnUpdate.AddDynamic(this, &AMyActor::HandleCounterUpdate);
    Action->Activate();
}
```

</details>

### Tween Vector To

![Tween Vector To node](../docs-assets/nodes/tween-vector-to.png)

Generic 3D vector interpolation, detached from any actor.

**Good for:** a spline offset, a light's world position, a procedural mesh parameter.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `From` | Vector |  | Start value. |
| `To` | Vector |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Tick Mode` | Tween Tick Mode | `Smooth` | Smooth glides every frame. Stepped jumps in Iterations steps and fires On Step at each one. *(advanced)* |
| `Iterations` | Integer | `10` | How many steps (Stepped tick mode) or random waypoints (wave and random nodes) the tween is split into. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**, **On Step**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.
* **On Step** fires once per step when Tick Mode is Stepped. Use it for clicks and ticks, so a sound plays once per change, not every frame.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleVectorUpdate(FTweenHandle Handle, FVector Value);

void AMyActor::StartVectorTween()
{
    UAsyncAction_TweenVectorTo* Action = UAsyncAction_TweenVectorTo::TweenVectorTo(
        this, FVector::ZeroVector, FVector(0.f, 0.f, 300.f), 1.0f, ETweenEase::EaseOutQuad);
    Action->OnUpdate.AddDynamic(this, &AMyActor::HandleVectorUpdate);
    Action->Activate();
}
```

</details>

### Tween Vector2D To

![Tween Vector2D To node](../docs-assets/nodes/tween-vector2d-to.png)

Generic 2D vector interpolation.

**Good for:** a UV offset, a joystick-driven aim reticle, a minimap icon position you're not routing through a widget slot.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `From` | Vector 2D |  | Start value. |
| `To` | Vector 2D |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Tick Mode` | Tween Tick Mode | `Smooth` | Smooth glides every frame. Stepped jumps in Iterations steps and fires On Step at each one. *(advanced)* |
| `Iterations` | Integer | `10` | How many steps (Stepped tick mode) or random waypoints (wave and random nodes) the tween is split into. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**, **On Step**. Each one gives you Handle (Tween Handle), Value (Vector 2D).

* **On Loop** fires at the end of each loop except the last one.
* **On Step** fires once per step when Tick Mode is Stepped. Use it for clicks and ticks, so a sound plays once per change, not every frame.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleVector2DUpdate(FTweenHandle Handle, FVector2D Value);

void AMyActor::StartVector2DTween()
{
    UAsyncAction_TweenVector2DTo* Action = UAsyncAction_TweenVector2DTo::TweenVector2DTo(
        this, FVector2D::ZeroVector, FVector2D(100.f, 50.f), 0.75f, ETweenEase::EaseOutQuad);
    Action->OnUpdate.AddDynamic(this, &AMyActor::HandleVector2DUpdate);
    Action->Activate();
}
```

</details>

### Tween Linear Color To

![Tween Linear Color To node](../docs-assets/nodes/tween-linear-color-to.png)

Generic color interpolation.

**Good for:** a light color shift, a post-process tint, any color value not already covered by a dedicated widget/material node.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `From` | Linear Color |  | Start value. |
| `To` | Linear Color |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Tick Mode` | Tween Tick Mode | `Smooth` | Smooth glides every frame. Stepped jumps in Iterations steps and fires On Step at each one. *(advanced)* |
| `Iterations` | Integer | `10` | How many steps (Stepped tick mode) or random waypoints (wave and random nodes) the tween is split into. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**, **On Step**. Each one gives you Handle (Tween Handle), Value (Linear Color).

* **On Loop** fires at the end of each loop except the last one.
* **On Step** fires once per step when Tick Mode is Stepped. Use it for clicks and ticks, so a sound plays once per change, not every frame.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleColorUpdate(FTweenHandle Handle, FLinearColor Value);

void AMyActor::StartColorTween()
{
    UAsyncAction_TweenLinearColorTo* Action = UAsyncAction_TweenLinearColorTo::TweenLinearColorTo(
        this, FLinearColor::White, FLinearColor::Red, 1.0f, ETweenEase::EaseOutQuad);
    Action->OnUpdate.AddDynamic(this, &AMyActor::HandleColorUpdate);
    Action->Activate();
}
```

</details>

### Tween Rotator To

![Tween Rotator To node](../docs-assets/nodes/tween-rotator-to.png)

Generic rotator interpolation, shortest-path.

**Good for:** a camera look-at blend, a turret aiming rotation, anything rotating that isn't an actor's own root transform.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `From` | Rotator |  | Start value. |
| `To` | Rotator |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Tick Mode` | Tween Tick Mode | `Smooth` | Smooth glides every frame. Stepped jumps in Iterations steps and fires On Step at each one. *(advanced)* |
| `Iterations` | Integer | `10` | How many steps (Stepped tick mode) or random waypoints (wave and random nodes) the tween is split into. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**, **On Step**. Each one gives you Handle (Tween Handle), Value (Rotator).

* **On Loop** fires at the end of each loop except the last one.
* **On Step** fires once per step when Tick Mode is Stepped. Use it for clicks and ticks, so a sound plays once per change, not every frame.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleRotatorUpdate(FTweenHandle Handle, FRotator Value);

void AMyActor::StartRotatorTween()
{
    UAsyncAction_TweenRotatorTo* Action = UAsyncAction_TweenRotatorTo::TweenRotatorTo(
        this, FRotator::ZeroRotator, FRotator(180.f, 0.f, 0.f), 1.0f, ETweenEase::EaseOutQuad);
    Action->OnUpdate.AddDynamic(this, &AMyActor::HandleRotatorUpdate);
    Action->Activate();
}
```

</details>

### Tween Transform To

![Tween Transform To node](../docs-assets/nodes/tween-transform-to.png)

Full loc/rot/scale blend in one call.

**Good for:** a procedural placement blend, a socket-driven attachment animation, any full-transform lerp you're not doing through an actor.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `From` | Transform |  | Start value. |
| `To` | Transform |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Tick Mode` | Tween Tick Mode | `Smooth` | Smooth glides every frame. Stepped jumps in Iterations steps and fires On Step at each one. *(advanced)* |
| `Iterations` | Integer | `10` | How many steps (Stepped tick mode) or random waypoints (wave and random nodes) the tween is split into. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**, **On Step**. Each one gives you Handle (Tween Handle), Value (Transform).

* **On Loop** fires at the end of each loop except the last one.
* **On Step** fires once per step when Tick Mode is Stepped. Use it for clicks and ticks, so a sound plays once per change, not every frame.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleTransformUpdate(FTweenHandle Handle, FTransform Value);

void AMyActor::StartTransformTween()
{
    FTransform StartTransform = FTransform::Identity;
    FTransform EndTransform(FRotator(0.f, 180.f, 0.f), FVector(200.f, 0.f, 100.f));
    UAsyncAction_TweenTransformTo* Action = UAsyncAction_TweenTransformTo::TweenTransformTo(
        this, StartTransform, EndTransform, 1.5f, ETweenEase::EaseOutQuad);
    Action->OnUpdate.AddDynamic(this, &AMyActor::HandleTransformUpdate);
    Action->Activate();
}
```

</details>

## Curved Values

![Curved Values](../docs-assets/values-bezier.gif)

### Tween Vector Bezier To

![Tween Vector Bezier To node](../docs-assets/nodes/tween-vector-bezier-to.png)

Value-tier cubic-Bezier curve between two Vectors via two control-point offsets - no target, just the raw curved value.

**Good for:** a curved camera dolly path, a procedural VFX trail, feeding a spline-less arc into a Niagara parameter.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `From` | Vector |  | Start value. |
| `To` | Vector |  | End value. The tween lands exactly on it, no rounding drift. |
| `Control A Offset` | Vector |  | Bends the curve near the start. An offset from the start point, not a world position. |
| `Control B Offset` | Vector |  | Bends the curve near the end. An offset from the end point, not a world position. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Curve Strength` | Float | `1` | Scales both control offsets. 0 is a straight line, 1 uses the offsets as they are. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleBezierVectorUpdate(FTweenHandle Handle, FVector Value);

void AMyActor::StartVectorBezierTween()
{
    UAsyncAction_TweenVectorBezierTo* Action = UAsyncAction_TweenVectorBezierTo::TweenVectorBezierTo(
        this, FVector::ZeroVector, FVector(500.f, 0.f, 0.f), 
        FVector(0.f, 200.f, 0.f), FVector(0.f, 200.f, 0.f), 1.0f, ETweenEase::EaseOutQuad);
    Action->OnUpdate.AddDynamic(this, &AMyActor::HandleBezierVectorUpdate);
    Action->Activate();
}
```

</details>

### Tween Vector2D Bezier To

![Tween Vector2D Bezier To node](../docs-assets/nodes/tween-vector2d-bezier-to.png)

Same curve, 2D.

**Good for:** a curved UI element driven through a custom draw call, or any 2D VFX/canvas path.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `From` | Vector 2D |  | Start value. |
| `To` | Vector 2D |  | End value. The tween lands exactly on it, no rounding drift. |
| `Control A Offset` | Vector 2D |  | Bends the curve near the start. An offset from the start point, not a world position. |
| `Control B Offset` | Vector 2D |  | Bends the curve near the end. An offset from the end point, not a world position. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Curve Strength` | Float | `1` | Scales both control offsets. 0 is a straight line, 1 uses the offsets as they are. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector 2D).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleBezierVector2DUpdate(FTweenHandle Handle, FVector2D Value);

void AMyActor::StartVector2DBezierTween()
{
    UAsyncAction_TweenVector2DBezierTo* Action = UAsyncAction_TweenVector2DBezierTo::TweenVector2DBezierTo(
        this, FVector2D::ZeroVector, FVector2D(300.f, 200.f),
        FVector2D(0.f, 150.f), FVector2D(0.f, 150.f), 1.0f, ETweenEase::EaseOutQuad);
    Action->OnUpdate.AddDynamic(this, &AMyActor::HandleBezierVector2DUpdate);
    Action->Activate();
}
```

</details>

## See Also

* [Wave, Random & Flicker](../nodes/wave-random-flicker.md)
* [Paths](../nodes/paths.md)
