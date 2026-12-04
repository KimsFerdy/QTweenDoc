# All Nodes

Every QuickTween node. Right-click in any Blueprint graph and type the name, or browse the **QuickTween** category.

<img src="../docs-assets/badges/free.png" height="22" alt="Free"> nodes are in the free **QuickTween Lite**. <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> nodes need **QuickTween**. The Control functions (Stop, Pause, Resume...) are in both.

| Node | Edition | Page | What it does |
| --- | --- | --- | --- |
| Tween Float To | <img src="../docs-assets/badges/free.png" height="22" alt="Free"> | [Values](../nodes/values.md) | Generic From/To float interpolation with the full Duration/Ease/Loop contract, no target required. |
| Tween Integer To | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Values](../nodes/values.md) | Same as Float To but stays a real integer the whole way through, not a float you round yourself. |
| Tween Vector To | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Values](../nodes/values.md) | Generic 3D vector interpolation, detached from any actor. |
| Tween Vector2D To | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Values](../nodes/values.md) | Generic 2D vector interpolation. |
| Tween Linear Color To | <img src="../docs-assets/badges/free.png" height="22" alt="Free"> | [Values](../nodes/values.md) | Generic color interpolation. |
| Tween Rotator To | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Values](../nodes/values.md) | Generic rotator interpolation, shortest-path. |
| Tween Transform To | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Values](../nodes/values.md) | Full loc/rot/scale blend in one call. |
| Tween Vector Bezier To | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Values](../nodes/values.md) | Value-tier cubic-Bezier curve between two Vectors via two control-point offsets - no target, just the raw curved value. |
| Tween Vector2D Bezier To | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Values](../nodes/values.md) | Same curve, 2D. |
| Tween Wave Float | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Mean-reverting random walk between a From/To range around a Base value, with a StabilityChance and an OnCrash event. |
| Tween Wave Integer | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Same wander, integer output. |
| Tween Random Float | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Plain jittering value between From/To - no mean-reversion, no crash event, just noise. |
| Tween Random Integer | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Same, integer. |
| Tween Flicker Float | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Discrete, dropout-capable multiplier flicker - random step intervals, occasional full dropouts to black, not a smooth curve. |
| Tween Flicker Integer | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Same stutter, snapped to whole numbers. |
| Tween Flicker Vector | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Three fully independent flicker channels (X/Y/Z), each on its own random schedule. |
| Tween Flicker Vector2D | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Same, two independent channels (X/Y). |
| Tween Flicker Color | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Wave, Random & Flicker](../nodes/wave-random-flicker.md) | Four independent flicker channels (R/G/B/A). |
| Tween Actor Location | <img src="../docs-assets/badges/free.png" height="22" alt="Free"> | [Actors](../nodes/actors.md) | Moves an actor's world location over Duration with easing. |
| Tween Actor Rotation | <img src="../docs-assets/badges/free.png" height="22" alt="Free"> | [Actors](../nodes/actors.md) | Rotates an actor to a target FRotator. |
| Tween Actor Scale | <img src="../docs-assets/badges/free.png" height="22" alt="Free"> | [Actors](../nodes/actors.md) | Scales an actor to a target FVector scale. |
| Tween Actor Location & Rotation | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Actors](../nodes/actors.md) | Moves and rotates together in one call, output as a single Transform. |
| Tween Component Relative Location | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Components](../nodes/components.md) | Moves a scene component's relative location (relative to its parent) over Duration with easing, optional sweep. |
| Tween Component Relative Rotation | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Components](../nodes/components.md) | Rotates a scene component to a target relative FRotator, shortest-path. |
| Tween Component Relative Scale | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Components](../nodes/components.md) | Scales a scene component to a target relative FVector scale. |
| Tween Component Relative Location & Rotation | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Components](../nodes/components.md) |  |
| Tween Widget Position | <img src="../docs-assets/badges/free.png" height="22" alt="Free"> | [Widgets](../nodes/widgets.md) | Moves a UMG widget's render translation. |
| Tween Widget Rotation | <img src="../docs-assets/badges/free.png" height="22" alt="Free"> | [Widgets](../nodes/widgets.md) | Rotates a widget's render angle. |
| Tween Widget Scale | <img src="../docs-assets/badges/free.png" height="22" alt="Free"> | [Widgets](../nodes/widgets.md) | Scales a widget's render scale. |
| Tween Widget Opacity | <img src="../docs-assets/badges/free.png" height="22" alt="Free"> | [Widgets](../nodes/widgets.md) | Fades a widget's render opacity. |
| Tween Actor Location (Bezier) | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) | Cubic-Bezier curved move via two control-point offsets, with optional bLookAtDirection to face the direction of travel. |
| Tween Component Relative Location (Bezier) | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) |  |
| Tween Widget Position (Bezier) | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) | Same curve, 2D, for UMG. |
| Tween Follow Spline Actor | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) | Moves an actor along a USplineComponent between a StartDistance and EndDistance (EndDistance = -1 means "ride the whole spline"), with optional bOrientToSpline to face travel direction. |
| Tween Follow Spline Component | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) |  |
| Tween Orbit Actor | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) | Circles an actor around a pivot point - or a live PivotActor that keeps updating - with adjustable radius-in/radius-out, arc angle, axis, and an optional Wobble for a non-perfect-circle orbit. |
| Tween Orbit Component | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) |  |
| Tween Orbit Widget | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) | Same orbital math, for UMG. |
| Tween Orbit Vector | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) | Same math, pure value output - with an explicit StartAngleDegrees pin since there's no actor position to derive a start angle from. |
| Tween Spiral To Actor | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) | Corkscrews from the actor's current position to a destination - or a live ToActor - with a decaying radius on its own separate RadiusEase, so the spiral visibly tightens as it lands. |
| Tween Spiral To Component | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) |  |
| Tween Magnet Pull Actor | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) | Moves toward a destination while getting pulled sideways toward a separate AttractorLocation - or a live AttractorActor - with distance-decaying pull via FalloffSharpness and Damping. |
| Tween Magnet Pull Component | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) |  |
| Tween Magnet Pull Widget | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) | Same magnetic-curve math, for UMG. |
| Tween Ricochet Actor | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) | Bounces an actor off a plane BounceCount times with decaying BounceHeight via Restitution, plus an optional bSpinOnBounce kick and a per-bounce OnBounce event. |
| Tween Ricochet Component | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Paths](../nodes/paths.md) |  |
| Shake Actor | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Effects](../nodes/effects.md) | Positional shake - FVector Amplitude + Frequency, decaying over Duration via the ease. |
| Shake Widget | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Effects](../nodes/effects.md) | Positional shake for a UMG widget. |
| Shake Component | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Effects](../nodes/effects.md) | Positional shake for a scene component - FVector Amplitude + Frequency, decaying over Duration via the ease. |
| Shake Actor Rotation | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Effects](../nodes/effects.md) | Angular shake - FRotator amplitude, same decay model as Shake Actor. |
| Shake Widget Rotation | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Effects](../nodes/effects.md) | Angular shake for a widget. |
| Shake Component Rotation | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Effects](../nodes/effects.md) |  |
| Punch Actor | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Effects](../nodes/effects.md) | Elastic offset-and-return via EaseOutElastic - the classic "punch" effect. |
| Punch Widget | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Effects](../nodes/effects.md) | Same, for widgets. |
| Punch Component | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Effects](../nodes/effects.md) | Elastic offset-and-return via EaseOutElastic on a scene component - the classic "punch" effect, component-scoped. |
| Pop Actor | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Effects](../nodes/effects.md) | Scales up then back down through a peak multiplier - a snappy uniform pop. |
| Pop Widget | <img src="../docs-assets/badges/free.png" height="22" alt="Free"> | [Effects](../nodes/effects.md) | Same, for widgets. |
| Pop Component | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Effects](../nodes/effects.md) |  |
| Pulse Actor | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Effects](../nodes/effects.md) | Looping gentle scale oscillation. |
| Pulse Widget | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Effects](../nodes/effects.md) | Same, for widgets. |
| Pulse Component | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Effects](../nodes/effects.md) |  |
| Typewriter Text | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Text & Card Effects](../nodes/ui-effects.md) | Reveals FText character by character at a CharsPerSecond rate, with an OnCharacter event per letter. |
| Counter | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Text & Card Effects](../nodes/ui-effects.md) | Animates a TextBlock's displayed integer from From to To with optional Prefix/Suffix. |
| Card Flip Widget | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Text & Card Effects](../nodes/ui-effects.md) | Flips a widget around its horizontal or vertical axis via RenderScale, with an OnMidpoint event to swap content and an optional MinScaleAtMidpoint for a full edge-on flatten. |
| Tween Material Scalar Parameter | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Materials](../nodes/materials.md) | Tweens a named scalar parameter on a UMaterialInstanceDynamic. |
| Tween Material Vector Parameter | <img src="../docs-assets/badges/pro.png" height="22" alt="Pro"> | [Materials](../nodes/materials.md) | Same, for an FLinearColor parameter. |
