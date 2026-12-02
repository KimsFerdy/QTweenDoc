# Components

**The same as the actor nodes, for one part of an actor.**

Animate a weapon mesh, a turret barrel or a camera boom without moving the whole actor. Everything is relative to the component's parent.

## Component Transform

![Component Transform](../docs-assets/component-tweens.gif)

### Tween Component Relative Location

![Tween Component Relative Location node](../docs-assets/nodes/tween-component-relative-location.png)

Moves a scene component's relative location (relative to its parent) over Duration with easing, optional sweep.

**Good for:** a weapon mesh recoiling on a first-person character, a turret barrel sliding back after firing, a socket-attached prop animating independently of its owning actor.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Vector |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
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
void HandleWeaponRecoilComplete(FTweenHandle Handle, FVector Value);

// In a character class, animating its own weapon mesh COMPONENT (not the actor):
UAsyncAction_TweenComponentRelativeLocation* Action = UAsyncAction_TweenComponentRelativeLocation::TweenComponentRelativeLocation(
    this, WeaponMeshComponent, FVector(-5.f, 0.f, 0.f), 0.08f, ETweenEase::EaseOutQuad);
Action->OnComplete.AddDynamic(this, &AMyCharacter::HandleWeaponRecoilComplete);
Action->Activate();
```

</details>

### Tween Component Relative Rotation

![Tween Component Relative Rotation node](../docs-assets/nodes/tween-component-relative-rotation.png)

Rotates a scene component to a target relative FRotator, shortest-path.

**Good for:** a turret barrel aiming independently of its base, a weapon sway/tilt, a camera component leaning into a turn without rotating the whole actor.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Rotator |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Rotator).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleTurretAimComplete(FTweenHandle Handle, FRotator Value);

// Aiming a turret barrel component independently of the turret base actor:
UAsyncAction_TweenComponentRelativeRotation* Action = UAsyncAction_TweenComponentRelativeRotation::TweenComponentRelativeRotation(
    this, BarrelComponent, FRotator(-15.f, 0.f, 0.f), 0.4f, ETweenEase::EaseOutQuad);
Action->OnComplete.AddDynamic(this, &ATurret::HandleTurretAimComplete);
Action->Activate();
```

</details>

### Tween Component Relative Scale

![Tween Component Relative Scale node](../docs-assets/nodes/tween-component-relative-scale.png)

Scales a scene component to a target relative FVector scale.

**Good for:** a weapon mesh scale-punch on pickup, a component-level "power up" bump, a turret head growing to telegraph a charge attack.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Vector |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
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
void HandlePickupPunchComplete(FTweenHandle Handle, FVector Value);

// Scale-punching a weapon mesh component on pickup, without touching the actor's own scale:
UAsyncAction_TweenComponentRelativeScale* Action = UAsyncAction_TweenComponentRelativeScale::TweenComponentRelativeScale(
    this, WeaponMeshComponent, FVector(1.2f, 1.2f, 1.2f), 0.15f, ETweenEase::EaseOutBack);
Action->OnComplete.AddDynamic(this, &AMyCharacter::HandlePickupPunchComplete);
Action->Activate();
```

</details>

### Tween Component Relative Location & Rotation

![Tween Component Relative Location & Rotation node](../docs-assets/nodes/tween-component-relative-location-and-rotation.png)

The component version of **Tween Actor Location & Rotation**. Same pins, but it animates one component relative to its parent instead of the whole actor.

**Good for:** a vehicle easing into a parking spot, a door that slides AND rotates, any move that needs loc+rot to land in perfect sync.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Scene Component |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To Location` | Vector |  | End location. |
| `To Rotation` | Rotator |  | End rotation. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Sweep` | Boolean | `false` | Check for collisions while moving, like Set Actor Location with Sweep on. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Transform).

* **On Loop** fires at the end of each loop except the last one.

## See Also

* [Actors](../nodes/actors.md)
* [Effects](../nodes/effects.md)
