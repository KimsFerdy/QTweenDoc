# Effects

**Shake, Punch, Pop and Pulse. Game feel in one node.**

Each effect comes in Actor, Widget and Component versions. They start from wherever the target is and always return to it.

## Shake

![Shake](../docs-assets/effect-shake.gif)

### Shake Actor

![Shake Actor node](../docs-assets/nodes/shake-actor.png)

Positional shake - FVector Amplitude + Frequency, decaying over Duration via the ease.

**Good for:** a camera shake on explosion, a hit-reaction shake on an enemy, a rumbling environment prop.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Amplitude` | Vector |  | How far it shakes, per axis. |
| `Frequency` | Float | `20` | How fast it shakes, in shakes per second. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**. Each one gives you Handle (Tween Handle), Value (Vector).

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleShakeComplete(FTweenHandle Handle, FVector Value);

// In your game code:
UAsyncAction_ShakeActor* Action = UAsyncAction_ShakeActor::ShakeActor(
    this, MyActor, FVector(10.f, 10.f, 5.f), 20.f, 0.8f);
Action->OnComplete.AddDynamic(this, &AMyActor::HandleShakeComplete);
Action->Activate();
```

</details>

### Shake Widget

![Shake Widget node](../docs-assets/nodes/shake-widget.png)

Positional shake for a UMG widget.

**Good for:** a "wrong answer" shaking input field, a damaged-HUD-element shake, a shaking notification for urgency.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Widget |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Amplitude` | Vector 2D |  | How far it shakes, per axis. |
| `Frequency` | Float | `20` | How fast it shakes, in shakes per second. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**. Each one gives you Handle (Tween Handle), Value (Vector 2D).

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleWidgetShakeComplete(FTweenHandle Handle, FVector2D Value);

// In your UI code:
UAsyncAction_ShakeWidget* Action = UAsyncAction_ShakeWidget::ShakeWidget(
    this, PanelWidget, FVector2D(15.f, 10.f), 25.f, 0.4f);
Action->OnComplete.AddDynamic(this, &UMyUserWidget::HandleWidgetShakeComplete);
Action->Activate();
```

</details>

### Shake Component

![Shake Component node](../docs-assets/nodes/shake-component.png)

Positional shake for a scene component - FVector Amplitude + Frequency, decaying over Duration via the ease.

**Good for:** weapon recoil kick on a first-person gun mesh, a camera component shake that doesn't move the actor's root, a turret barrel rattling after a hit.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Amplitude` | Vector |  | How far it shakes, per axis. |
| `Frequency` | Float | `20` | How fast it shakes, in shakes per second. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**. Each one gives you Handle (Tween Handle), Value (Vector).

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleWeaponShakeComplete(FTweenHandle Handle, FVector Value);

// Recoil shake on the gun mesh COMPONENT, not the whole character:
UAsyncAction_ShakeComponent* Action = UAsyncAction_ShakeComponent::ShakeComponent(
    this, WeaponMeshComponent, FVector(1.5f, 0.f, 1.f), 30.f, 0.15f);
Action->OnComplete.AddDynamic(this, &AMyCharacter::HandleWeaponShakeComplete);
Action->Activate();
```

</details>

### Shake Actor Rotation

![Shake Actor Rotation node](../docs-assets/nodes/shake-actor-rotation.png)

Angular shake - FRotator amplitude, same decay model as Shake Actor.

**Good for:** a camera that visibly wobbles from a nearby explosion, a stunned enemy's head-wobble.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Amplitude Degrees` | Rotator |  | How far it shakes, in degrees per axis. |
| `Frequency` | Float | `20` | How fast it shakes, in shakes per second. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**. Each one gives you Handle (Tween Handle), Value (Rotator).

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleRotationShakeComplete(FTweenHandle Handle, FRotator Value);

// In your game code:
UAsyncAction_ShakeActorRotation* Action = UAsyncAction_ShakeActorRotation::ShakeActorRotation(
    this, CameraActor, FRotator(5.f, 10.f, 2.f), 15.f, 0.6f);
Action->OnComplete.AddDynamic(this, &AMyActor::HandleRotationShakeComplete);
Action->Activate();
```

</details>

### Shake Widget Rotation

![Shake Widget Rotation node](../docs-assets/nodes/shake-widget-rotation.png)

Angular shake for a widget.

**Good for:** a wobbling warning icon, a glitching alert badge.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Widget |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Amplitude Degrees` | Float | `5` | How far it shakes, in degrees per axis. |
| `Frequency` | Float | `20` | How fast it shakes, in shakes per second. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**. Each one gives you Handle (Tween Handle), Value (Float).

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleWidgetRotationComplete(FTweenHandle Handle, float Value);

// In your UI code:
UAsyncAction_ShakeWidgetRotation* Action = UAsyncAction_ShakeWidgetRotation::ShakeWidgetRotation(
    this, ButtonWidget, 8.f, 20.f, 0.5f);
Action->OnComplete.AddDynamic(this, &UMyUserWidget::HandleWidgetRotationComplete);
Action->Activate();
```

</details>

### Shake Component Rotation

The component version of **Shake Actor Rotation**. Same pins, but it animates one component relative to its parent instead of the whole actor.

**Good for:** a camera that visibly wobbles from a nearby explosion, a stunned enemy's head-wobble.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Amplitude Degrees` | Rotator |  | How far it shakes, in degrees per axis. |
| `Frequency` | Float | `20` | How fast it shakes, in shakes per second. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**. Each one gives you Handle (Tween Handle), Value (Rotator).

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleTurretBarrelWobbleComplete(FTweenHandle Handle, FRotator Value);

// Angular rattle on a turret barrel component, independent of the turret base actor:
UAsyncAction_ShakeComponentRotation* Action = UAsyncAction_ShakeComponentRotation::ShakeComponentRotation(
    this, BarrelComponent, FRotator(3.f, 3.f, 0.f), 25.f, 0.3f);
Action->OnComplete.AddDynamic(this, &ATurret::HandleTurretBarrelWobbleComplete);
Action->Activate();
```

</details>

## Punch

![Punch](../docs-assets/effect-punch.gif)

### Punch Actor

![Punch Actor node](../docs-assets/nodes/punch-actor.png)

Elastic offset-and-return via EaseOutElastic - the classic "punch" effect.

**Good for:** a hit-reaction knockback, a 3D prop bouncing on interaction.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Punch Offset` | Vector |  | How far it gets knocked before springing back. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutElastic` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**. Each one gives you Handle (Tween Handle), Value (Vector).

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandlePunchComplete(FTweenHandle Handle, FVector Value);

// In your game code:
UAsyncAction_PunchActor* Action = UAsyncAction_PunchActor::PunchActor(
    this, EnemyActor, FVector(100.f, 0.f, 50.f), 0.4f, ETweenEase::EaseOutElastic);
Action->OnComplete.AddDynamic(this, &AMyActor::HandlePunchComplete);
Action->Activate();
```

</details>

### Punch Widget

Same, for widgets.

**Good for:** a button that punches outward on click, an icon that reacts elastically to a notification.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Widget |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Punch Offset` | Vector 2D |  | How far it gets knocked before springing back. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutElastic` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**. Each one gives you Handle (Tween Handle), Value (Vector 2D).

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleWidgetPunchComplete(FTweenHandle Handle, FVector2D Value);

// In your UI code:
UAsyncAction_PunchWidget* Action = UAsyncAction_PunchWidget::PunchWidget(
    this, ButtonWidget, FVector2D(75.f, 50.f), 0.35f);
Action->OnComplete.AddDynamic(this, &UMyUserWidget::HandleWidgetPunchComplete);
Action->Activate();
```

</details>

### Punch Component

![Punch Component node](../docs-assets/nodes/punch-component.png)

Elastic offset-and-return via EaseOutElastic on a scene component - the classic "punch" effect, component-scoped.

**Good for:** weapon muzzle kick on every shot, a turret barrel punch on impact, a component-level hit reaction that doesn't yank the whole actor.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Punch Offset` | Vector |  | How far it gets knocked before springing back. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutElastic` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**. Each one gives you Handle (Tween Handle), Value (Vector).

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleMuzzleKickComplete(FTweenHandle Handle, FVector Value);

// Muzzle kick on every shot, punching the weapon mesh COMPONENT backward and springing it back:
UAsyncAction_PunchComponent* Action = UAsyncAction_PunchComponent::PunchComponent(
    this, WeaponMeshComponent, FVector(-3.f, 0.f, 0.f), 0.12f, ETweenEase::EaseOutElastic);
Action->OnComplete.AddDynamic(this, &AMyCharacter::HandleMuzzleKickComplete);
Action->Activate();
```

</details>

## Pop

![Pop](../docs-assets/effect-pop.gif)

### Pop Actor

![Pop Actor node](../docs-assets/nodes/pop-actor.png)

Scales up then back down through a peak multiplier - a snappy uniform pop.

**Good for:** a pickup collect feedback, a spawn-in pop for an enemy or prop.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Peak Scale Multiplier` | Float | `1.2` | How big it gets at the peak. 1.2 is 20% bigger. |
| `Duration` | Float | `0.3` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `Linear` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**. Each one gives you Handle (Tween Handle), Value (Vector).

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandlePopComplete(FTweenHandle Handle, FVector Value);

// In your game code:
UAsyncAction_PopActor* Action = UAsyncAction_PopActor::PopActor(
    this, SpawnedActor, 1.5f, 0.4f);
Action->OnComplete.AddDynamic(this, &AMyActor::HandlePopComplete);
Action->Activate();
```

</details>

### Pop Widget

![Pop Widget node](../docs-assets/nodes/pop-widget.png)

Same, for widgets.

**Good for:** an achievement icon popping in, a notification badge that pops when a count increments.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Widget |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Peak Scale Multiplier` | Float | `1.2` | How big it gets at the peak. 1.2 is 20% bigger. |
| `Duration` | Float | `0.3` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `Linear` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**. Each one gives you Handle (Tween Handle), Value (Vector 2D).

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleWidgetPopComplete(FTweenHandle Handle, FVector2D Value);

// In your UI code:
UAsyncAction_PopWidget* Action = UAsyncAction_PopWidget::PopWidget(
    this, NotificationWidget, 1.3f, 0.3f);
Action->OnComplete.AddDynamic(this, &UMyUserWidget::HandleWidgetPopComplete);
Action->Activate();
```

</details>

### Pop Component

![Pop Component node](../docs-assets/nodes/pop-component.png)

The component version of **Pop Actor**. Same pins, but it animates one component relative to its parent instead of the whole actor.

**Good for:** a pickup collect feedback, a spawn-in pop for an enemy or prop.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Peak Scale Multiplier` | Float | `1.2` | How big it gets at the peak. 1.2 is 20% bigger. |
| `Duration` | Float | `0.3` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `Linear` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**. Each one gives you Handle (Tween Handle), Value (Vector).

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandlePickupPopComplete(FTweenHandle Handle, FVector Value);

// Scale-pop on a pickup's mesh component, not the whole actor:
UAsyncAction_PopComponent* Action = UAsyncAction_PopComponent::PopComponent(
    this, PickupMeshComponent, 1.4f, 0.25f);
Action->OnComplete.AddDynamic(this, &AMyPickup::HandlePickupPopComplete);
Action->Activate();
```

</details>

## Pulse

![Pulse](../docs-assets/effect-pulse.gif)

### Pulse Actor

![Pulse Actor node](../docs-assets/nodes/pulse-actor.png)

Looping gentle scale oscillation.

**Good for:** a glowing interactable prop breathing in and out, an idle "look at me" cue on a quest marker.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Peak Scale Multiplier` | Float | `1.05` | How big it gets at the peak. 1.2 is 20% bigger. |
| `Duration` | Float | `0.8` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseInOutSine` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Loop` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandlePulseLoop(FTweenHandle Handle, FVector Value);

// In your game code:
UAsyncAction_PulseActor* Action = UAsyncAction_PulseActor::PulseActor(
    this, PowerupActor, 1.1f, 1.0f, ETweenEase::EaseInOutSine, 0.f, false, ETweenLoopMode::Loop, 0);
Action->OnLoop.AddDynamic(this, &AMyActor::HandlePulseLoop);
Action->Activate();
```

</details>

### Pulse Widget

![Pulse Widget node](../docs-assets/nodes/pulse-widget.png)

Same, for widgets.

**Good for:** a pulsing "new" badge, a breathing call-to-action button.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Widget |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Peak Scale Multiplier` | Float | `1.05` | How big it gets at the peak. 1.2 is 20% bigger. |
| `Duration` | Float | `0.8` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseInOutSine` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Loop` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector 2D).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleWidgetPulseUpdate(FTweenHandle Handle, FVector2D Value);

// In your UI code:
UAsyncAction_PulseWidget* Action = UAsyncAction_PulseWidget::PulseWidget(
    this, IconWidget, 1.08f, 0.6f, ETweenEase::EaseInOutSine, 0.f, false, ETweenLoopMode::Loop, 3);
Action->OnUpdate.AddDynamic(this, &UMyUserWidget::HandleWidgetPulseUpdate);
Action->Activate();
```

</details>

### Pulse Component

![Pulse Component node](../docs-assets/nodes/pulse-component.png)

The component version of **Pulse Actor**. Same pins, but it animates one component relative to its parent instead of the whole actor.

**Good for:** a glowing interactable prop breathing in and out, an idle "look at me" cue on a quest marker.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Peak Scale Multiplier` | Float | `1.05` | How big it gets at the peak. 1.2 is 20% bigger. |
| `Duration` | Float | `0.8` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseInOutSine` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Loop` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Single Capture` | Boolean | `false` | Retriggering while it's still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleComponentPulseUpdate(FTweenHandle Handle, FVector Value);

// Idle breathing pulse on an interactable prop's mesh component:
UAsyncAction_PulseComponent* Action = UAsyncAction_PulseComponent::PulseComponent(
    this, GlowMeshComponent, 1.05f, 1.0f, ETweenEase::EaseInOutSine, 0.f, false, ETweenLoopMode::Loop, 0);
Action->OnUpdate.AddDynamic(this, &AInteractableProp::HandleComponentPulseUpdate);
Action->Activate();
```

</details>

## Tips & Gotchas

* Triggering an effect a lot (every hit, every click)? Turn on **Single Capture**, or repeated triggers build on each other and the target drifts.
* Effects and normal tweens on the same property replace each other. Shake Actor stops a running Tween Actor Location on that actor.

## See Also

* [Hit Feedback](../recipes/hit-feedback.md)
* [Button Hover & Click](../recipes/button-hover.md)
