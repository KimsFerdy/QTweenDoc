# Actors

**Move, rotate and scale actors with one node.**

## Actor Transform

![Actor Transform](../docs-assets/actor-tweens.gif)

### Tween Actor Location

![Tween Actor Location node](../docs-assets/nodes/tween-actor-location.png)

Moves an actor's world location over Duration with easing.

**Good for:** a sliding door, a moving platform, a homing collectible.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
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
UCLASS()
class AMyDoorActor : public AActor
{
    GENERATED_BODY()

    void SlideOpen()
    {
        UAsyncAction_TweenActorLocation* Action = UAsyncAction_TweenActorLocation::TweenActorLocation(
            this, this, GetActorLocation() + FVector(0.f, 200.f, 0.f), 0.75f, ETweenEase::EaseOutQuad);

        Action->OnComplete.AddDynamic(this, &AMyDoorActor::HandleSlideComplete);
        Action->Activate();
    }

    UFUNCTION()
    void HandleSlideComplete(FTweenHandle Handle, FVector Value)
    {
        UE_LOG(LogTemp, Log, TEXT("Door finished sliding to %s"), *Value.ToString());
    }
};
```

</details>

### Tween Actor Rotation

![Tween Actor Rotation node](../docs-assets/nodes/tween-actor-rotation.png)

Rotates an actor to a target FRotator.

**Good for:** a turning turret, a spinning collectible, a door swinging open on its hinge.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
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
void HandleRotationComplete(FTweenHandle Handle, FRotator Value);

// In some UObject-derived class:
UAsyncAction_TweenActorRotation* Action = UAsyncAction_TweenActorRotation::TweenActorRotation(
    this, MyTargetActor, FRotator(0.0f, 360.0f, 0.0f), 2.0f, ETweenEase::EaseInOutQuad);
Action->OnComplete.AddDynamic(this, &AMyCharacter::HandleRotationComplete);
Action->Activate();
```

</details>

### Tween Actor Scale

![Tween Actor Scale node](../docs-assets/nodes/tween-actor-scale.png)

Scales an actor to a target FVector scale.

**Good for:** a growing/shrinking pickup, a "power up" scale bump, an intro scale-in for a spawned actor.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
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
void HandleScaleComplete(FTweenHandle Handle, FVector Value);

// In some UObject-derived class:
UAsyncAction_TweenActorScale* Action = UAsyncAction_TweenActorScale::TweenActorScale(
    this, MyTargetActor, FVector(2.0f, 2.0f, 2.0f), 1.0f, ETweenEase::EaseOutBounce);
Action->OnComplete.AddDynamic(this, &AMyCharacter::HandleScaleComplete);
Action->Activate();
```

</details>

### Tween Actor Location & Rotation

![Tween Actor Location & Rotation node](../docs-assets/nodes/tween-actor-location-and-rotation.png)

Moves and rotates together in one call, output as a single Transform.

**Good for:** a vehicle easing into a parking spot, a door that slides AND rotates, any move that needs loc+rot to land in perfect sync.

Both land on the same frame, guaranteed. No more location finishing a frame before rotation.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Actor |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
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

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleLocRotComplete(FTweenHandle Handle, FTransform Value);

// In some UObject-derived class:
UAsyncAction_TweenActorLocationAndRotation* Action = UAsyncAction_TweenActorLocationAndRotation::TweenActorLocationAndRotation(
    this, MyTargetActor, FVector(500.0f, 500.0f, 100.0f), FRotator(0.0f, 180.0f, 0.0f), 1.5f, ETweenEase::EaseOutQuad, 0.0f, false, true);
Action->OnComplete.AddDynamic(this, &AMyCharacter::HandleLocRotComplete);
Action->Activate();
```

</details>

## Tips & Gotchas

* These start from wherever the actor is right now, so there's no From pin.
* Need a curve, an orbit or a bounce? See [Paths](paths.md).
* For a part of an actor, like a weapon mesh, use [Components](components.md).

## See Also

* [Components](../nodes/components.md)
* [Paths](../nodes/paths.md)
