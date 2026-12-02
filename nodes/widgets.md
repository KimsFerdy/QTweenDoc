# Widgets

**Fade, slide, spin and scale UMG widgets. No Widget Animation tracks.**

These animate the widget's render transform and opacity, so they don't fight the layout. A widget in a Vertical Box slides from its spot in the box and back.

## Widget Transform

![Widget Transform](../docs-assets/widget-tweens.gif)

### Tween Widget Position

![Tween Widget Position node](../docs-assets/nodes/tween-widget-position.png)

Moves a UMG widget's render translation.

**Good for:** a sliding-in notification panel, a menu item that slides into place, a drag-release snap-back.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Widget |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Vector 2D |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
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
void HandlePositionComplete(FTweenHandle Handle, FVector2D Value);

// In some UObject-derived class or UUserWidget:
UAsyncAction_TweenWidgetPosition* Action = UAsyncAction_TweenWidgetPosition::TweenWidgetPosition(
    this, MyButton, FVector2D(400.0f, 300.0f), 0.8f, ETweenEase::EaseOutCubic);
Action->OnComplete.AddDynamic(this, &UMyHUD::HandlePositionComplete);
Action->Activate();
```

</details>

### Tween Widget Rotation

![Tween Widget Rotation node](../docs-assets/nodes/tween-widget-rotation.png)

Rotates a widget's render angle.

**Good for:** a spinning loading icon, a card that tilts on hover, a compass needle.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Widget |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Float |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Float).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleRotationComplete(FTweenHandle Handle, float Value);

// In some UObject-derived class or UUserWidget:
UAsyncAction_TweenWidgetRotation* Action = UAsyncAction_TweenWidgetRotation::TweenWidgetRotation(
    this, MySpinner, 360.0f, 1.5f, ETweenEase::Linear);
Action->OnComplete.AddDynamic(this, &UMyHUD::HandleRotationComplete);
Action->Activate();
```

</details>

### Tween Widget Scale

![Tween Widget Scale node](../docs-assets/nodes/tween-widget-scale.png)

Scales a widget's render scale.

**Good for:** a button press-down squash, a hover-grow effect, a modal popping into view.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Widget |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Vector 2D |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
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
void HandleScaleComplete(FTweenHandle Handle, FVector2D Value);

// In some UObject-derived class or UUserWidget:
UAsyncAction_TweenWidgetScale* Action = UAsyncAction_TweenWidgetScale::TweenWidgetScale(
    this, MyPanel, FVector2D(1.5f, 1.5f), 0.6f, ETweenEase::EaseOutElastic);
Action->OnComplete.AddDynamic(this, &UMyHUD::HandleScaleComplete);
Action->Activate();
```

</details>

### Tween Widget Opacity

![Tween Widget Opacity node](../docs-assets/nodes/tween-widget-opacity.png)

Fades a widget's render opacity.

**Good for:** a "hit it repeatedly" combo counter Pop, a rapid-fire Punch on a weapon mesh, anything a player might trigger faster than the effect's own Duration.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Widget |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `To` | Float |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Float).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleOpacityComplete(FTweenHandle Handle, float Value);

// In some UObject-derived class or UUserWidget:
UAsyncAction_TweenWidgetOpacity* Action = UAsyncAction_TweenWidgetOpacity::TweenWidgetOpacity(
    this, MyOverlay, 0.0f, 0.5f, ETweenEase::EaseInQuad);
Action->OnComplete.AddDynamic(this, &UMyHUD::HandleOpacityComplete);
Action->Activate();
```

</details>

## Tips & Gotchas

* Position is an offset from where the layout puts the widget. To slide in from the left, set the widget's render translation to (-400, 0) first, then tween to (0, 0).
* Use Real Time for pause menus, so they still animate while the game is paused.

## See Also

* [Menu Slide-In](../recipes/menu-slide-in.md)
* [Text & Card Effects](../nodes/ui-effects.md)
