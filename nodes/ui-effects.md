# Text & Card Effects

**Typewriter text, rolling numbers and card flips.**

## Typewriter Text

![Typewriter Text](../docs-assets/typewriter.gif)

### Typewriter Text

![Typewriter Text node](../docs-assets/nodes/typewriter-text.png)

Reveals FText character by character at a CharsPerSecond rate, with an OnCharacter event per letter.

**Good for:** dialogue boxes, visual-novel text, a terminal/hacking-minigame text reveal.

There's no Duration pin. Characters Per Second sets the pace instead.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Text Block |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Full Text` | Text |  | The whole text to type out. |
| `Chars Per Second` | Float | `30` | Typing speed. Duration comes from this and the text length. |
| `Ease` | Tween Ease | `Linear` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Character**, **On Complete**. Each one gives you Handle (Tween Handle), Value (Text).

* **On Character** fires each time a new character appears. Use it for typing sounds.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleCharacterAppear(FTweenHandle Handle, FText Value);

// In your UI code:
UAsyncAction_TypewriterText* Action = UAsyncAction_TypewriterText::TypewriterText(
    this, DialogTextBlock, FText::FromString("Hello, World!"), 25.f, ETweenEase::Linear);
Action->OnCharacter.AddDynamic(this, &UMyUserWidget::HandleCharacterAppear);
Action->Activate();
```

</details>

## Counter

![Counter](../docs-assets/counter.gif)

### Counter

![Counter node](../docs-assets/nodes/counter.png)

Animates a TextBlock's displayed integer from From to To with optional Prefix/Suffix.

**Good for:** a score tally-up, a currency counter after a purchase, a stat-reveal screen.

This one has a From pin, because a text block's current number can't be read back reliably.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Text Block |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `From` | Integer |  | Start value. |
| `To` | Integer |  | End value. The tween lands exactly on it, no rounding drift. |
| `Duration` | Float | `0.5` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Prefix` | Text | `FText()` | Text before the number, like "$". *(advanced)* |
| `Suffix` | Text | `FText()` | Text after the number, like " pts". *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Complete**. Each one gives you Handle (Tween Handle), Value (Integer).

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleCounterUpdate(FTweenHandle Handle, int32 Value);

// In your UI code:
UAsyncAction_Counter* Action = UAsyncAction_Counter::Counter(
    this, ScoreTextBlock, 0, 9999, 2.5f, ETweenEase::EaseOutQuad, 0.f, false, 
    FText::FromString("Score: "), FText::FromString(" pts"));
Action->OnUpdate.AddDynamic(this, &UMyUserWidget::HandleCounterUpdate);
Action->Activate();
```

</details>

## Card Flip

![Card Flip](../docs-assets/card-flip.gif)

### Card Flip Widget

![Card Flip Widget node](../docs-assets/nodes/card-flip-widget.png)

Flips a widget around its horizontal or vertical axis via RenderScale, with an OnMidpoint event to swap content and an optional MinScaleAtMidpoint for a full edge-on flatten.

**Good for:** a trading-card reveal, a coin flip, a settings toggle that flips to reveal its new state.

| Pin | Type | Default | What it does |
| --- | --- | --- | --- |
| `Target` | Widget |  | What gets animated. If it's destroyed mid-tween, the tween stops quietly and On Complete doesn't fire. |
| `Flip Axis` | Tween Flip Axis 2D | `Horizontal` | Flip horizontally or vertically. |
| `Duration` | Float | `0.6` | How long it takes, in seconds. 0 snaps straight to the end. |
| `Ease` | Tween Ease | `EaseInOutQuad` | The motion curve. See [Easing](../easing.md). |
| `Min Scale At Midpoint` | Float | `0` | How thin the card gets halfway through the flip. 0 is fully edge-on. |
| `Delay` | Float | `0` | Seconds to wait before starting. The value holds still until then. *(advanced)* |
| `Use Real Time` | Boolean | `false` | Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI. *(advanced)* |
| `Loop Mode` | Tween Loop Mode | `Once` | Once, Loop (restart from the start), or PingPong (go back and forth). *(advanced)* |
| `Loop Count` | Integer | `0` | How many times to loop. 0 means forever (On Complete never fires then). *(advanced)* |
| `Custom Curve` | Curve Float |  | Your own Curve Float asset. Only used when Ease is set to Custom Curve. *(advanced)* |

Outputs: **On Started**, **On Update**, **On Midpoint**, **On Complete**, **On Loop**. Each one gives you Handle (Tween Handle), Value (Vector 2D).

* **On Midpoint** fires when the card is edge-on. Swap the front image for the back here.
* **On Loop** fires at the end of each loop except the last one.

<details>
<summary>C++</summary>

```cpp
UFUNCTION()
void HandleCardFlipMidpoint(FTweenHandle Handle, FVector2D Value);

// In your UI code:
UAsyncAction_CardFlipWidget* Action = UAsyncAction_CardFlipWidget::CardFlipWidget(
    this, CardWidget, ETweenFlipAxis2D::Horizontal, 0.6f, ETweenEase::EaseInOutQuad, 0.5f);
Action->OnMidpoint.AddDynamic(this, &UMyUserWidget::HandleCardFlipMidpoint);
Action->Activate();
```

</details>

## See Also

* [Score Counter](../recipes/score-counter.md)
