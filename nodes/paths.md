# Paths

**Arcs, splines, orbits, spirals, magnet pulls and bounces.**

These move things along a shape instead of a straight line. Most have Actor, Component and Widget versions with the same pins.

## Bezier Arcs

![Bezier Arcs](../docs-assets/path-bezier.gif)

### Tween Actor Location (Bezier)

![Tween Actor Location (Bezier) node](../docs-assets/nodes/tween-actor-location-bezier.png)

Cubic-Bezier curved move via two control-point offsets, with optional bLookAtDirection to face the direction of travel.

**Good for:** a lobbed grenade throw, a homing missile that visibly curves, a swooping cutscene camera move.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Vector |  | End value. The tween lands exactly on it, no rounding drift. |
| `Control A Offset` | Vector |  | Bends the curve near the start. An offset from the start point, not a world position. |
| `Control B Offset` | Vector |  | Bends the curve near the end. An offset from the end point, not a world position. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Look At Direction` | Boolean | `false` | Turn to face the direction of travel along the curve. |
| `Curve Strength` | Float | `1` | Scales both control offsets. 0 is a straight line, 1 uses the offsets as they are. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Sweep` | Boolean | `false` | Check for collisions while moving, like Set Actor Location with Sweep on. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UCLASS()
class AGrenadeActor : public AActor
{
    GENERATED_BODY()

    void ThrowAt(FVector LandingSpot)
    {
        UAsyncAction_TweenActorLocationBezier* Action = UAsyncAction_TweenActorLocationBezier::TweenActorLocationBezier(
            this, this, LandingSpot,
            FVector(0.f, 0.f, 300.f),   // ControlAOffset: lofts the start of the arc upward
            FVector(0.f, 0.f, 150.f),   // ControlBOffset: eases the arc back down near landing
            1.2f, ETweenEase::EaseInOutSine,
            /*bLookAtDirection=*/true);

        Action->OnComplete.AddDynamic(this, &AGrenadeActor::HandleLanded);
        Action->Activate();
    }

    UFUNCTION()
    void HandleLanded(FTweenHandle Handle, FVector Value)
    {
        // detonate
    }
};
```

</details>

### Tween Component Relative Location (Bezier)

![Tween Component Relative Location (Bezier) node](../docs-assets/nodes/tween-component-relative-location-bezier.png)

The component version of **Tween Actor Location (Bezier)**. Same pins, but it animates one component relative to its parent instead of the whole actor.

**Good for:** a lobbed grenade throw, a homing missile that visibly curves, a swooping cutscene camera move.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Vector |  | End value. The tween lands exactly on it, no rounding drift. |
| `Control A Offset` | Vector |  | Bends the curve near the start. An offset from the start point, not a world position. |
| `Control B Offset` | Vector |  | Bends the curve near the end. An offset from the end point, not a world position. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Look At Direction` | Boolean | `false` | Turn to face the direction of travel along the curve. |
| `Curve Strength` | Float | `1` | Scales both control offsets. 0 is a straight line, 1 uses the offsets as they are. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Sweep` | Boolean | `false` | Check for collisions while moving, like Set Actor Location with Sweep on. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.

### Tween Widget Position (Bezier)

![Tween Widget Position (Bezier) node](../docs-assets/nodes/tween-widget-position-bezier.png)

Same curve, 2D, for UMG.

**Good for:** a swooping notification entrance, a card dealing across the screen on a curve instead of a straight line.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Widget |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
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
void OnWidgetTweenComplete(FTweenHandle Handle, FVector2D Value);

// In your UWidget/actor code:
UAsyncAction_TweenWidgetPositionBezier* Action = UAsyncAction_TweenWidgetPositionBezier::TweenWidgetPositionBezier(
    GetOwningPlayer(),
    MyButton,
    FVector2D(500.f, 300.f),
    FVector2D(100.f, 50.f),
    FVector2D(-100.f, 50.f),
    1.0f);
Action->OnComplete.AddDynamic(this, &AMyActor::OnWidgetTweenComplete);
Action->Activate();
```

</details>

## Follow a Spline

![Follow a Spline](../docs-assets/path-spline.gif)

### Tween Follow Spline Actor

![Tween Follow Spline Actor node](../docs-assets/nodes/tween-follow-spline-actor.png)

Moves an actor along a USplineComponent between a StartDistance and EndDistance (EndDistance = -1 means "ride the whole spline"), with optional bOrientToSpline to face travel direction.

**Good for:** a cutscene camera flythrough, a patrolling enemy on a fixed rail, a cable-car/minecart ride along an authored path.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Spline Component` | Spline Component |  | The spline to follow. |
| `Start Distance` | Float | `0` | Where on the spline to start, in units along it. |
| `End Distance` | Float | `-1` | Where on the spline to stop. Below 0 means the end of the spline. |
| `Duration` | Float | `2` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `Linear` | The motion curve. See [Easing](../easing.md). |
| `Orient To Spline` | Boolean | `true` | Rotate to match the spline's direction as it moves. |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Sweep` | Boolean | `false` | Check for collisions while moving, like Set Actor Location with Sweep on. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void OnSplineComplete(FTweenHandle Handle, FVector Value);

// In your actor code (SplineActor is an AActor with a USplineComponent):
UAsyncAction_TweenFollowSplineActor* Action = UAsyncAction_TweenFollowSplineActor::TweenFollowSplineActor(
    this,
    CameraActor,
    SplineActor->FindComponentByClass<USplineComponent>(),
    0.f,
    -1.f,
    5.0f,
    ETweenEase::EaseInOutQuad,
    true);
Action->OnComplete.AddDynamic(this, &AMyActor::OnSplineComplete);
Action->Activate();
```

</details>

### Tween Follow Spline Component

![Tween Follow Spline Component node](../docs-assets/nodes/tween-follow-spline-component.png)

The component version of **Tween Follow Spline Actor**. Same pins, but it animates one component relative to its parent instead of the whole actor.

**Good for:** a cutscene camera flythrough, a patrolling enemy on a fixed rail, a cable-car/minecart ride along an authored path.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Spline Component` | Spline Component |  | The spline to follow. |
| `Start Distance` | Float | `0` | Where on the spline to start, in units along it. |
| `End Distance` | Float | `-1` | Where on the spline to stop. Below 0 means the end of the spline. |
| `Duration` | Float | `2` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `Linear` | The motion curve. See [Easing](../easing.md). |
| `Orient To Spline` | Boolean | `true` | Rotate to match the spline's direction as it moves. |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Sweep` | Boolean | `false` | Check for collisions while moving, like Set Actor Location with Sweep on. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.

## Orbit

![Orbit](../docs-assets/path-orbit.gif)

### Tween Orbit Actor

![Tween Orbit Actor node](../docs-assets/nodes/tween-orbit-actor.png)

Circles an actor around a pivot point - or a live PivotActor that keeps updating - with adjustable radius-in/radius-out, arc angle, axis, and an optional Wobble for a non-perfect-circle orbit.

**Good for:** an RPG's orbiting stat icon around a portrait, a satellite circling a planet prop, a magic-circle VFX ring of orbiting motes.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Pivot Location` | Vector |  | World point to orbit around. |
| `Arc Angle Degrees` | Float | `360` | How far around to go. 360 is a full lap, 720 is two. |
| `Radius From` | Float | `200` | Orbit radius at the start. |
| `Radius To` | Float | `200` | Orbit radius at the end. Different from Radius From makes it spiral in or out. |
| `Duration` | Float | `2` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `Linear` | The motion curve. See [Easing](../easing.md). |
| `Axis` | Vector | `0, 0, 1` | The axis to orbit around. (0, 0, 1) orbits flat around Z. *(advanced)* |
| `Wobble` | Float | `0` | Adds an in-and-out wobble to the radius. 0 is a clean circle. *(advanced)* |
| `Pivot Actor` | Actor |  | Actor to orbit around. Overrides Pivot Location and follows the actor if it moves. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Sweep` | Boolean | `false` | Check for collisions while moving, like Set Actor Location with Sweep on. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void OnOrbitComplete(FTweenHandle Handle, FVector Value);

// In your actor code:
UAsyncAction_TweenOrbitActor* Action = UAsyncAction_TweenOrbitActor::TweenOrbitActor(
    this,
    SatelliteActor,
    FVector(0.f, 0.f, 100.f),
    360.f,
    200.f,
    200.f,
    3.0f);
Action->OnComplete.AddDynamic(this, &AMyActor::OnOrbitComplete);
Action->Activate();
```

</details>

### Tween Orbit Component

![Tween Orbit Component node](../docs-assets/nodes/tween-orbit-component.png)

The component version of **Tween Orbit Actor**. Same pins, but it animates one component relative to its parent instead of the whole actor.

**Good for:** an RPG's orbiting stat icon around a portrait, a satellite circling a planet prop, a magic-circle VFX ring of orbiting motes.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Pivot Location` | Vector |  | World point to orbit around. |
| `Arc Angle Degrees` | Float | `360` | How far around to go. 360 is a full lap, 720 is two. |
| `Radius From` | Float | `200` | Orbit radius at the start. |
| `Radius To` | Float | `200` | Orbit radius at the end. Different from Radius From makes it spiral in or out. |
| `Duration` | Float | `2` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `Linear` | The motion curve. See [Easing](../easing.md). |
| `Axis` | Vector | `0, 0, 1` | The axis to orbit around. (0, 0, 1) orbits flat around Z. *(advanced)* |
| `Wobble` | Float | `0` | Adds an in-and-out wobble to the radius. 0 is a clean circle. *(advanced)* |
| `Pivot Actor` | Actor |  | Actor to orbit around. Overrides Pivot Location and follows the actor if it moves. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Sweep` | Boolean | `false` | Check for collisions while moving, like Set Actor Location with Sweep on. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.

### Tween Orbit Widget

![Tween Orbit Widget node](../docs-assets/nodes/tween-orbit-widget.png)

Same orbital math, for UMG.

**Good for:** the classic orbiting-stat-icon-around-a-portrait look, or any UI element circling a central icon.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Widget |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Pivot Position` | Vector 2D |  | Screen point to orbit around, in the widget's parent space. |
| `Arc Angle Degrees` | Float | `360` | How far around to go. 360 is a full lap, 720 is two. |
| `Radius From` | Float | `100` | Orbit radius at the start. |
| `Radius To` | Float | `100` | Orbit radius at the end. Different from Radius From makes it spiral in or out. |
| `Duration` | Float | `2` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `Linear` | The motion curve. See [Easing](../easing.md). |
| `Wobble` | Float | `0` | Adds an in-and-out wobble to the radius. 0 is a clean circle. *(advanced)* |
| `Pivot Widget` | Widget |  | Widget to orbit around. Overrides Pivot Position. *(advanced)* |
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
void OnWidgetOrbitComplete(FTweenHandle Handle, FVector2D Value);

// In your widget/actor code:
UAsyncAction_TweenOrbitWidget* Action = UAsyncAction_TweenOrbitWidget::TweenOrbitWidget(
    GetOwningPlayer(),
    IconWidget,
    FVector2D(400.f, 300.f),
    360.f,
    150.f,
    150.f,
    2.5f);
Action->OnComplete.AddDynamic(this, &AMyActor::OnWidgetOrbitComplete);
Action->Activate();
```

</details>

### Tween Orbit Vector

![Tween Orbit Vector node](../docs-assets/nodes/tween-orbit-vector.png)

Same math, pure value output - with an explicit StartAngleDegrees pin since there's no actor position to derive a start angle from.

**Good for:** driving a spawn ring for a Niagara system, or any orbiting position you need as a raw value rather than one attached to an actor or widget.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Pivot` | Vector |  | Point the value orbits around. |
| `Start Angle Degrees` | Float | `0` | Where on the circle to start, in degrees. |
| `Arc Angle Degrees` | Float | `360` | How far around to go. 360 is a full lap, 720 is two. |
| `Radius From` | Float | `200` | Orbit radius at the start. |
| `Radius To` | Float | `200` | Orbit radius at the end. Different from Radius From makes it spiral in or out. |
| `Duration` | Float | `2` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `Linear` | The motion curve. See [Easing](../easing.md). |
| `Axis` | Vector | `0, 0, 1` | The axis to orbit around. (0, 0, 1) orbits flat around Z. *(advanced)* |
| `Wobble` | Float | `0` | Adds an in-and-out wobble to the radius. 0 is a clean circle. *(advanced)* |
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
void OnOrbitVectorUpdate(FTweenHandle Handle, FVector Value);

// In your actor code:
UAsyncAction_TweenOrbitVector* Action = UAsyncAction_TweenOrbitVector::TweenOrbitVector(
    this,
    FVector(0.f, 0.f, 0.f),
    0.f,
    360.f,
    250.f,
    250.f,
    4.0f);
Action->OnUpdate.AddDynamic(this, &AMyActor::OnOrbitVectorUpdate);
Action->Activate();
```

</details>

## Spiral

![Spiral](../docs-assets/path-spiral.gif)

### Tween Spiral To Actor

![Tween Spiral To Actor node](../docs-assets/nodes/tween-spiral-to-actor.png)

Corkscrews from the actor's current position to a destination - or a live ToActor - with a decaying radius on its own separate RadiusEase, so the spiral visibly tightens as it lands.

**Good for:** a portal-suck vortex effect, a homing magic projectile that spirals into its target, a "sucked into a black hole" death effect.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Vector |  | End value. The tween lands exactly on it, no rounding drift. |
| `Revolutions` | Float | `3` | How many turns the spiral makes on the way. |
| `Radius` | Float | `100` | How wide the spiral is at the start. |
| `Duration` | Float | `1` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseInOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Radius Ease` | Tween Ease | `EaseOutQuad` | Ease for how the spiral closes in, separate from the travel ease. *(advanced)* |
| `To Actor` | Actor |  | Actor to spiral into. Follows it if it moves. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Sweep` | Boolean | `false` | Check for collisions while moving, like Set Actor Location with Sweep on. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |
| `Radius Custom Curve` | Curve Float |  | Curve Float for the radius, when Radius Ease is Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void OnSpiralComplete(FTweenHandle Handle, FVector Value);

// In your actor code:
UAsyncAction_TweenSpiralToActor* Action = UAsyncAction_TweenSpiralToActor::TweenSpiralToActor(
    this,
    ProjectileActor,
    FVector(500.f, 500.f, 0.f),
    4.f,
    80.f,
    2.0f);
Action->OnComplete.AddDynamic(this, &AMyActor::OnSpiralComplete);
Action->Activate();
```

</details>

### Tween Spiral To Component

![Tween Spiral To Component node](../docs-assets/nodes/tween-spiral-to-component.png)

The component version of **Tween Spiral To Actor**. Same pins, but it animates one component relative to its parent instead of the whole actor.

**Good for:** a portal-suck vortex effect, a homing magic projectile that spirals into its target, a "sucked into a black hole" death effect.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Vector |  | End value. The tween lands exactly on it, no rounding drift. |
| `Revolutions` | Float | `3` | How many turns the spiral makes on the way. |
| `Radius` | Float | `100` | How wide the spiral is at the start. |
| `Duration` | Float | `1` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseInOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Radius Ease` | Tween Ease | `EaseOutQuad` | Ease for how the spiral closes in, separate from the travel ease. *(advanced)* |
| `To Actor` | Actor |  | Actor to spiral into. Follows it if it moves. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Sweep` | Boolean | `false` | Check for collisions while moving, like Set Actor Location with Sweep on. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |
| `Radius Custom Curve` | Curve Float |  | Curve Float for the radius, when Radius Ease is Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.

## Magnet Pull

![Magnet Pull](../docs-assets/path-magnet.gif)

### Tween Magnet Pull Actor

![Tween Magnet Pull Actor node](../docs-assets/nodes/tween-magnet-pull-actor.png)

Moves toward a destination while getting pulled sideways toward a separate AttractorLocation - or a live AttractorActor - with distance-decaying pull via FalloffSharpness and Damping.

**Good for:** a coin/pickup that visibly gets sucked toward the player from off to the side, a "magnetic loot" gathering effect.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Vector |  | End value. The tween lands exactly on it, no rounding drift. |
| `Attractor Location` | Vector |  | World point that pulls on the path. |
| `Pull Strength` | Float | `200` | How hard the attractor bends the path. |
| `Duration` | Float | `1` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseInOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Falloff Sharpness` | Float | `1` | How fast the pull fades with distance. Higher keeps it tight around the attractor. *(advanced)* |
| `Damping` | Float | `0` | Takes the edge off the pull, 0 to 1. 1 cancels it completely. *(advanced)* |
| `Attractor Actor` | Actor |  | Actor that pulls on the path. Overrides Attractor Location. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Sweep` | Boolean | `false` | Check for collisions while moving, like Set Actor Location with Sweep on. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void OnMagnetPullUpdate(FTweenHandle Handle, FVector Value);

// In your actor code:
UAsyncAction_TweenMagnetPullActor* Action = UAsyncAction_TweenMagnetPullActor::TweenMagnetPullActor(
    this,
    DrivenActor,
    FVector(1000.f, 0.f, 0.f),
    FVector(500.f, 0.f, 0.f),
    150.f,
    1.5f);
Action->OnUpdate.AddDynamic(this, &AMyActor::OnMagnetPullUpdate);
Action->Activate();
```

</details>

### Tween Magnet Pull Component

![Tween Magnet Pull Component node](../docs-assets/nodes/tween-magnet-pull-component.png)

The component version of **Tween Magnet Pull Actor**. Same pins, but it animates one component relative to its parent instead of the whole actor.

**Good for:** a coin/pickup that visibly gets sucked toward the player from off to the side, a "magnetic loot" gathering effect.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Vector |  | End value. The tween lands exactly on it, no rounding drift. |
| `Attractor Location` | Vector |  | World point that pulls on the path. |
| `Pull Strength` | Float | `200` | How hard the attractor bends the path. |
| `Duration` | Float | `1` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseInOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Falloff Sharpness` | Float | `1` | How fast the pull fades with distance. Higher keeps it tight around the attractor. *(advanced)* |
| `Damping` | Float | `0` | Takes the edge off the pull, 0 to 1. 1 cancels it completely. *(advanced)* |
| `Attractor Actor` | Actor |  | Actor that pulls on the path. Overrides Attractor Location. *(advanced)* |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Sweep` | Boolean | `false` | Check for collisions while moving, like Set Actor Location with Sweep on. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.

### Tween Magnet Pull Widget

![Tween Magnet Pull Widget node](../docs-assets/nodes/tween-magnet-pull-widget.png)

Same magnetic-curve math, for UMG.

**Good for:** a UI coin/currency icon flying toward a wallet icon with that same magnetic curve.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Widget |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Vector 2D |  | End value. The tween lands exactly on it, no rounding drift. |
| `Attractor Position` | Vector 2D |  | Screen point that pulls on the path. |
| `Pull Strength` | Float | `100` | How hard the attractor bends the path. |
| `Duration` | Float | `1` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseInOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Falloff Sharpness` | Float | `1` | How fast the pull fades with distance. Higher keeps it tight around the attractor. *(advanced)* |
| `Damping` | Float | `0` | Takes the edge off the pull, 0 to 1. 1 cancels it completely. *(advanced)* |
| `Attractor Widget` | Widget |  | Widget that pulls on the path. Overrides Attractor Position. *(advanced)* |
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
void OnWidgetMagnetComplete(FTweenHandle Handle, FVector2D Value);

// In your widget/actor code:
UAsyncAction_TweenMagnetPullWidget* Action = UAsyncAction_TweenMagnetPullWidget::TweenMagnetPullWidget(
    GetOwningPlayer(),
    TargetWidget,
    FVector2D(600.f, 400.f),
    FVector2D(300.f, 200.f),
    120.f,
    1.0f);
Action->OnComplete.AddDynamic(this, &AMyActor::OnWidgetMagnetComplete);
Action->Activate();
```

</details>

## Ricochet

![Ricochet](../docs-assets/path-ricochet.gif)

### Tween Ricochet Actor

![Tween Ricochet Actor node](../docs-assets/nodes/tween-ricochet-actor.png)

Bounces an actor off a plane BounceCount times with decaying BounceHeight via Restitution, plus an optional bSpinOnBounce kick and a per-bounce OnBounce event.

**Good for:** a skipping stone across water, a grenade bouncing before it detonates, a bouncing collectible landing on the ground.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Vector |  | End value. The tween lands exactly on it, no rounding drift. |
| `Plane Location` | Vector |  | A point on the surface to bounce on. |
| `Plane Normal` | Vector | `0, 0, 1` | Which way the bounce surface faces. (0, 0, 1) is a flat floor. |
| `Bounce Count` | Integer | `3` | How many bounces before it settles. |
| `Bounce Height` | Float | `150` | Height of the first bounce. Later ones shrink by Restitution. |
| `Restitution` | Float | `0.6` | How much bounce is kept each time, 0 to 1. 0.5 halves every bounce. |
| `Duration` | Float | `1.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `Linear` | The motion curve. See [Easing](../easing.md). |
| `Spin On Bounce` | Boolean | `false` | Kick a little spin on each bounce. |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Sweep` | Boolean | `false` | Check for collisions while moving, like Set Actor Location with Sweep on. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Bounce**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Bounce** fires each time it hits the surface. Play your impact sound here.
* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void OnRicochetBounce(FTweenHandle Handle, FVector Value);

UFUNCTION()
void OnRicochetComplete(FTweenHandle Handle, FVector Value);

// In your actor code:
UAsyncAction_TweenRicochetActor* Action = UAsyncAction_TweenRicochetActor::TweenRicochetActor(
    this,
    BallActor,
    FVector(800.f, 800.f, 0.f),
    FVector(0.f, 0.f, 0.f),
    FVector(0.f, 0.f, 1.f),
    4,
    200.f,
    0.7f,
    3.0f);
Action->OnBounce.AddDynamic(this, &AMyActor::OnRicochetBounce);
Action->OnComplete.AddDynamic(this, &AMyActor::OnRicochetComplete);
Action->Activate();
```

</details>

### Tween Ricochet Component

![Tween Ricochet Component node](../docs-assets/nodes/tween-ricochet-component.png)

The component version of **Tween Ricochet Actor**. Same pins, but it animates one component relative to its parent instead of the whole actor.

**Good for:** a skipping stone across water, a grenade bouncing before it detonates, a bouncing collectible landing on the ground.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Vector |  | End value. The tween lands exactly on it, no rounding drift. |
| `Plane Location` | Vector |  | A point on the surface to bounce on. |
| `Plane Normal` | Vector | `0, 0, 1` | Which way the bounce surface faces. (0, 0, 1) is a flat floor. |
| `Bounce Count` | Integer | `3` | How many bounces before it settles. |
| `Bounce Height` | Float | `150` | Height of the first bounce. Later ones shrink by Restitution. |
| `Restitution` | Float | `0.6` | How much bounce is kept each time, 0 to 1. 0.5 halves every bounce. |
| `Duration` | Float | `1.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `Linear` | The motion curve. See [Easing](../easing.md). |
| `Spin On Bounce` | Boolean | `false` | Kick a little spin on each bounce. |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Sweep` | Boolean | `false` | Check for collisions while moving, like Set Actor Location with Sweep on. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Bounce**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Bounce** fires each time it hits the surface. Play your impact sound here.
* **On Loop** fires at the end of each loop except the last one.

## See Also

* [Actors](../nodes/actors.md)
* [Values](../nodes/values.md)
