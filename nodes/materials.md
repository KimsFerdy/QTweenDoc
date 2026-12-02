# Materials

**Tween a scalar or color parameter on a material.**

Pass a **Dynamic Material Instance** (from Create Dynamic Material Instance) and the parameter name from your material.

## Material Parameters

![Material Parameters](../docs-assets/materials.gif)

### Tween Material Scalar Parameter

![Tween Material Scalar Parameter node](../docs-assets/nodes/tween-material-scalar-parameter.png)

Tweens a named scalar parameter on a UMaterialInstanceDynamic.

**Good for:** a dissolve effect, an emissive glow pulse, a shader-driven fade that isn't just widget opacity.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Material Instance Dynamic |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Parameter Name` | Name |  | The material parameter to animate. Must match the name in your material. |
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
void OnDissolveUpdate(FTweenHandle Handle, float Value);

// In your actor code (DynamicMaterial is a UMaterialInstanceDynamic):
UAsyncAction_TweenMaterialScalarParameter* Action = UAsyncAction_TweenMaterialScalarParameter::TweenMaterialScalarParameter(
    this,
    DynamicMaterial,
    FName(TEXT("Dissolve")),
    1.0f,
    2.0f,
    ETweenEase::EaseInQuad);
Action->OnUpdate.AddDynamic(this, &AMyActor::OnDissolveUpdate);
Action->Activate();
```

</details>

### Tween Material Vector Parameter

![Tween Material Vector Parameter node](../docs-assets/nodes/tween-material-vector-parameter.png)

Same, for an FLinearColor parameter.

**Good for:** a material tint flash on hit, a color-shifting shader effect, an emissive color pulse.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Material Instance Dynamic |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Parameter Name` | Name |  | The material parameter to animate. Must match the name in your material. |
| `To` | Linear Color |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Linear Color).

* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void OnEmissiveColorComplete(FTweenHandle Handle, FLinearColor Value);

// In your actor code (DynamicMaterial is a UMaterialInstanceDynamic):
UAsyncAction_TweenMaterialVectorParameter* Action = UAsyncAction_TweenMaterialVectorParameter::TweenMaterialVectorParameter(
    this,
    DynamicMaterial,
    FName(TEXT("EmissiveColor")),
    FLinearColor::Red,
    1.5f,
    ETweenEase::EaseOutQuad);
Action->OnComplete.AddDynamic(this, &AMyActor::OnEmissiveColorComplete);
Action->Activate();
```

</details>

## Tips & Gotchas

* The parameter name must match exactly, including capitals.
* For UMG images, get the image's dynamic material and pass that in.
