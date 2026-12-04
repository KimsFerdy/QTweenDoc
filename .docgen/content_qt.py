PIN_DOCS = {
    'Target': 'What gets animated. If it\'s destroyed mid-tween, the tween stops quietly and On Complete doesn\'t fire.',
    'From': 'Start value.',
    'To': 'End value. The tween lands exactly on it, no rounding drift.',
    'Duration': 'How long it takes, in seconds. 0 snaps straight to the end.',
    'Ease': 'The motion curve. See [Easing](../easing.md).',
    'Delay': 'Seconds to wait before starting. The value holds still until then.',
    'bUseRealTime': 'Ignore game pause and time dilation. Turn on for pause menus and slow-mo UI.',
    'LoopMode': 'Once, Loop (restart from the start), or PingPong (go back and forth).',
    'LoopCount': 'How many times to loop. 0 means forever (On Complete never fires then).',
    'CustomCurve': 'Your own Curve Float asset. Only used when Ease is set to Custom Curve.',
    'TickMode': 'Smooth glides every frame. Stepped jumps in Iterations steps and fires On Step at each one.',
    'Iterations': 'How many steps (Stepped tick mode) or random waypoints (wave and random nodes) the tween is split into.',
    'bSweep': 'Check for collisions while moving, like Set Actor Location with Sweep on.',
    'bSingleCapture': 'Retriggering while it\'s still running reuses the original rest value, so repeated shakes or pops never build up. Turn this on for anything you trigger a lot.',
    'ToLocation': 'End location.',
    'ToRotation': 'End rotation.',
    'ControlAOffset': 'Bends the curve near the start. An offset from the start point, not a world position.',
    'ControlBOffset': 'Bends the curve near the end. An offset from the end point, not a world position.',
    'CurveStrength': 'Scales both control offsets. 0 is a straight line, 1 uses the offsets as they are.',
    'bLookAtDirection': 'Turn to face the direction of travel along the curve.',
    'SplineComponent': 'The spline to follow.',
    'StartDistance': 'Where on the spline to start, in units along it.',
    'EndDistance': 'Where on the spline to stop. Below 0 means the end of the spline.',
    'bOrientToSpline': 'Rotate to match the spline\'s direction as it moves.',
    'PivotLocation': 'World point to orbit around.',
    'PivotActor': 'Actor to orbit around. Overrides Pivot Location and follows the actor if it moves.',
    'PivotPosition': 'Screen point to orbit around, in the widget\'s parent space.',
    'PivotWidget': 'Widget to orbit around. Overrides Pivot Position.',
    'Pivot': 'Point the value orbits around.',
    'Axis': 'The axis to orbit around. (0, 0, 1) orbits flat around Z.',
    'ArcAngleDegrees': 'How far around to go. 360 is a full lap, 720 is two.',
    'StartAngleDegrees': 'Where on the circle to start, in degrees.',
    'RadiusFrom': 'Orbit radius at the start.',
    'RadiusTo': 'Orbit radius at the end. Different from Radius From makes it spiral in or out.',
    'Wobble': 'Adds an in-and-out wobble to the radius. 0 is a clean circle.',
    'ToActor': 'Actor to spiral into. Follows it if it moves.',
    'Revolutions': 'How many turns the spiral makes on the way.',
    'Radius': 'How wide the spiral is at the start.',
    'RadiusEase': 'Ease for how the spiral closes in, separate from the travel ease.',
    'RadiusCustomCurve': 'Curve Float for the radius, when Radius Ease is Custom Curve.',
    'AttractorLocation': 'World point that pulls on the path.',
    'AttractorActor': 'Actor that pulls on the path. Overrides Attractor Location.',
    'AttractorPosition': 'Screen point that pulls on the path.',
    'AttractorWidget': 'Widget that pulls on the path. Overrides Attractor Position.',
    'PullStrength': 'How hard the attractor bends the path.',
    'FalloffSharpness': 'How fast the pull fades with distance. Higher keeps it tight around the attractor.',
    'Damping': 'Takes the edge off the pull, 0 to 1. 1 cancels it completely.',
    'PlaneLocation': 'A point on the surface to bounce on.',
    'PlaneNormal': 'Which way the bounce surface faces. (0, 0, 1) is a flat floor.',
    'BounceCount': 'How many bounces before it settles.',
    'BounceHeight': 'Height of the first bounce. Later ones shrink by Restitution.',
    'Restitution': 'How much bounce is kept each time, 0 to 1. 0.5 halves every bounce.',
    'bSpinOnBounce': 'Kick a little spin on each bounce.',
    'Amplitude': 'How far it shakes, per axis.',
    'AmplitudeDegrees': 'How far it shakes, in degrees per axis.',
    'Frequency': 'How fast it shakes, in shakes per second.',
    'PunchOffset': 'How far it gets knocked before springing back.',
    'PeakScaleMultiplier': 'How big it gets at the peak. 1.2 is 20% bigger.',
    'FlipAxis': 'Flip horizontally or vertically.',
    'MinScaleAtMidpoint': 'How thin the card gets halfway through the flip. 0 is fully edge-on.',
    'FullText': 'The whole text to type out.',
    'CharsPerSecond': 'Typing speed. Duration comes from this and the text length.',
    'Prefix': 'Text before the number, like "$".',
    'Suffix': 'Text after the number, like " pts".',
    'ParameterName': 'The material parameter to animate. Must match the name in your material.',
    'Base': 'The resting value the wave keeps drifting back to.',
    'BaseValue': 'The value being flickered. The output is this times the current flicker multiplier.',
    'StabilityChance': 'Chance each step stays calm, 0 to 1. Also how hard it pulls back to Base. Low values crash more.',
    'NoiseAmount': 'How wild each step is, 0 to 1, scaled by the From-To range.',
    'MinMultiplier': 'Dimmest normal flicker level.',
    'MaxMultiplier': 'Brightest normal flicker level.',
    'DropoutChance': 'Chance each step cuts out completely, 0 to 1.',
    'DropoutMultiplier': 'Level during a dropout. 0 is fully off.',
    'MinStepInterval': 'Shortest time between flicker changes, in seconds.',
    'MaxStepInterval': 'Longest time between flicker changes, in seconds.',
}

EVENT_DOCS = {
    'OnLoop': '**On Loop** fires at the end of each loop except the last one.',
    'OnStep': '**On Step** fires once per step when Tick Mode is Stepped. Use it for clicks and ticks, so a sound plays once per change, not every frame.',
    'OnCrash': '**On Crash** fires when the wave makes a sudden drop.',
    'OnBounce': '**On Bounce** fires each time it hits the surface. Play your impact sound here.',
    'OnMidpoint': '**On Midpoint** fires when the card is edge-on. Swap the front image for the back here.',
    'OnCharacter': '**On Character** fires each time a new character appears. Use it for typing sounds.',
}

NODE_NOTES = {
    'Typewriter Text': 'There\'s no Duration pin. Characters Per Second sets the pace instead.',
    'Counter': 'This one has a From pin, because a text block\'s current number can\'t be read back reliably.',
    'Tween Actor Location & Rotation': 'Both land on the same frame, guaranteed. No more location finishing a frame before rotation.',
}

CONTROL_DOCS = {
    'StopTween': 'Stops one tween right where it is. On Complete doesn\'t fire.',
    'StopAllTweensOnActor': 'Stops every tween running on this actor.',
    'StopAllTweensOnWidget': 'Stops every tween running on this widget.',
    'StopAllTweens': 'Stops every tween in the world. Handy before a game-over screen.',
    'PauseTween': 'Freezes a tween where it is.',
    'ResumeTween': 'Continues a paused tween.',
    'IsTweenActive': 'True while the tween is running or paused.',
    'GetTweenProgress': 'How far along it is, 0 to 1.',
}

EASE_DOCS = {}
_FAM = {
    'Sine': 'gentle', 'Quad': 'soft', 'Cubic': 'medium', 'Quart': 'strong', 'Quint': 'very strong', 'Expo': 'sharpest',
    'Circ': 'sudden', 'Back': 'overshoots a little', 'Elastic': 'springs past and wobbles', 'Bounce': 'bounces',
}
for _fam, _feel in _FAM.items():
    EASE_DOCS['EaseIn' + _fam] = 'Starts slow, ends fast. {}.'.format(_feel.capitalize())
    EASE_DOCS['EaseOut' + _fam] = 'Starts fast, ends slow. {}.'.format(_feel.capitalize())
    EASE_DOCS['EaseInOut' + _fam] = 'Slow at both ends. {}.'.format(_feel.capitalize())
EASE_DOCS['Linear'] = 'Constant speed. Robotic, good for progress bars and scrolling.'
EASE_DOCS['CustomCurve'] = 'Uses the node\'s Custom Curve asset. Falls back to Linear if none is set.'
EASE_DOCS['EaseOutQuad'] += ' **The default.** Good for almost all UI.'

PAGES = [
dict(slug='README', title='QuickTween',
     tagline='One node, one working animation. Tween widgets, actors, components, materials and plain values from Blueprint, with no Timeline assets and no Tick.',
     gifs=[('hero.gif', 'Already captured. Keep the existing hero.gif from the old README.')],
     intro='''Animating something small in Unreal usually means a Timeline asset, a curve, and a Tick or Update event to wire it in. Do that fifty times and your Blueprints are mostly animation plumbing.

QuickTween is 66 nodes that each do one animation in one node. Fade a widget, slide a door, shake the camera target, roll up a score, flicker a light. You pick a node, set where it goes and how long it takes, and it runs.''',
     sections=[
('What You Can Animate', '''| Page | What\'s on it |
| --- | --- |
| [Values](nodes/values.md) | Float, Integer, Vector, Vector 2D, Color, Rotator, Transform, Bezier curves |
| [Wave, Random & Flicker](nodes/wave-random-flicker.md) | Stock-price wanders, plain noise, broken-light flicker |
| [Actors](nodes/actors.md) | Location, rotation, scale, location + rotation together |
| [Components](nodes/components.md) | The same, for a weapon mesh or turret barrel on an actor |
| [Widgets](nodes/widgets.md) | Position, rotation, scale, opacity |
| [Paths](nodes/paths.md) | Bezier arcs, splines, orbits, spirals, magnet pulls, bounces |
| [Effects](nodes/effects.md) | Shake, Punch, Pop, Pulse |
| [Text & Card Effects](nodes/ui-effects.md) | Typewriter text, number counter, card flip |
| [Materials](nodes/materials.md) | Scalar and vector material parameters |
| [Control](nodes/control.md) | Stop, pause, resume, check progress |

Full list: [All Nodes](reference/all-nodes.md).

**Free or Pro?** Every node picture carries a badge. **FREE** nodes come with **[QuickTween Lite](https://www.fab.com/listings/ad0e89d7-eba7-4f9d-9fba-76c9f4cb0c20)**, the free edition. **PREMIUM** nodes need the full **QuickTween**. Lite and the full version use the same node names, so when you upgrade, your Blueprints keep working. Remove Lite first, the two can't be installed side by side.'''),
('How It Works', '''* **One node, one animation.** No setup, no tween object to create first.
* **Every node has the same pins.** To, Duration, Ease, Delay. Learn one node and you know all of them.
* **30 eases built in.** Pick from a dropdown, no curve assets.
* **Safe by default.** If the actor or widget gets destroyed, its tween stops quietly. No errors, no crashes.
* **Fast.** Every tween runs from one central tick with pooled memory. A tween is a small struct, not an object.
* **Blueprint and C++.** Every node has a C++ example in these docs.'''),
('Where to Start', '''New here? [Installation](getting-started/installation.md), then [Your First Tween](getting-started/first-tween.md). Two minutes.

Then read [Core Concepts](getting-started/core-concepts.md). It\'s short, and it explains the one thing everyone gets wrong: the unnamed exec pin.'''),
('Supported Engines', 'Unreal Engine 5.2 and up. Windows, Mac, Linux, Android and iOS.'),
('Support', 'Questions or bugs: [GitHub issues](https://github.com/KimsFerdy/QTweenDoc/issues). Video tutorials: [youtube.com/@kimscode](https://www.youtube.com/@kimscode).'),
     ]),

dict(slug='getting-started/installation', title='Installation',
     gifs=[('install-search.png', 'A Blueprint graph with the right-click menu open and "Tween" typed, showing the QuickTween category')],
     sections=[
('From Fab', '1. In the **Epic Games Launcher**, open **Fab Library** and find **QuickTween**.\n2. Click **Install to Engine** and pick your engine version.\n3. In your project, open **Edit > Plugins**, search **QuickTween**, tick it, and restart.'),
('Check It Worked', 'Right-click in any Blueprint graph and type **Tween**. You should see a **QuickTween** category with Values, Actor, Component, Widget, Effects, Material and Control under it.'),
('From C++', 'Add the module to your `.Build.cs`:\n\n```csharp\nPublicDependencyModuleNames.Add("QuickTween");\n```\n\nThen see [C++ API](../cpp/cpp-api.md).'),
('Next', '[Your First Tween](first-tween.md).'),
     ]),

dict(slug='getting-started/first-tween', title='Your First Tween',
     intro='This fades a widget in when it appears. It takes about two minutes.',
     gifs=[('first-tween-graph.png', 'Already captured. Keep the existing first-tween-graph.png from the old README.'),
           ('first-tween-result.gif', 'The result: a menu panel fading in from 0 to 1 opacity over 0.3 s', 'The result')],
     sections=[
('1. Start Invisible', 'Open your Widget Blueprint, select the panel you want to fade in, and set its **Render Opacity** to `0` in the Details panel.'),
('2. Add the Node', 'In the Graph, from **Event Construct**, right-click and add **Tween Widget Opacity**.\n\n* **Target**: your panel.\n* **To**: `1`.\n* **Duration**: `0.3`.\n* **Ease**: leave it on Ease Out Quad.'),
('3. Play', 'Press Play. The panel fades in. That\'s a tween.'),
('4. Do Something After', 'Drag from **On Complete** and add another node, say **Pop Widget** on a button inside the panel. It runs after the fade finishes.\n\nDon\'t use the first, unnamed exec pin for this. That one fires straight away, not at the end. [Core Concepts](core-concepts.md) explains why.'),
('Next', '* [Core Concepts](core-concepts.md): the pins every node shares.\n* [Recipes](../recipes/button-hover.md): ready-made effects.'),
     ]),

dict(slug='getting-started/core-concepts', title='Core Concepts',
     intro='Every QuickTween node works the same way. Learn this page once and every node makes sense.',
     gifs=[('node-anatomy.png', 'Already captured. The Tween Float To node screenshot from the old README gallery.'),
           ('chaining.gif', 'Two widgets: B wired from On Complete (starts after A) vs B wired from the unnamed pin (starts with A), side by side', 'On Complete vs the unnamed pin')],
     sections=[
('The Input Pins', '''Every node has these:

| Pin | What it does |
| --- | --- |
| **To** | Where it ends up. |
| **Duration** | Seconds. Default 0.5. |
| **Ease** | The motion curve, default Ease Out Quad. See [Easing](../easing.md). |
| **Delay** | Seconds to wait first. |
| **Use Real Time** | Keeps running while the game is paused or in slow motion. |
| **Loop Mode / Loop Count** | Once, Loop or PingPong, and how many times. 0 = forever. |

Value nodes also have **From**. Actor, widget and component nodes don't: they start from wherever the thing is right now.

Pins marked *advanced* are hidden under the node\'s little arrow. Click it to see them.'''),
('The Output Pins', '''| Pin | Fires |
| --- | --- |
| *(unnamed, first)* | **Immediately.** Same frame the tween starts. |
| **On Started** | Immediately, with the start value. |
| **On Update** | Every frame while it runs, with the current value. |
| **On Complete** | Once, at the end, with the exact end value. |
| **On Loop** | At the end of each loop except the last. |

Every output gives you a **Handle** (to stop or pause this tween later) and the current **Value**.'''),
('The Unnamed Pin Fires Straight Away', '''This is the one that trips everyone up.

The first exec pin on every node has no name. It's Unreal's own async-node pin, and it fires **the moment the tween starts**, not when it ends.

| You want | Wire |
| --- | --- |
| B after A ends | A's **On Complete** to B |
| B at the same time as A | A's unnamed pin to B |
| A gap before B | B's **Delay** pin |
| Something that follows A exactly | A's **On Update**, using its **Value** |'''),
('Never Start a Tween From On Update', 'On Update fires every frame. A tween node wired to it starts a new tween every frame, and they pile up. Wire a node\'s On Update back into itself and the editor will run out of memory. If you need a value to follow another tween, *set* it from On Update; don\'t start a new tween there.'),
('A New Tween Replaces the Old One', 'Start a tween on something that\'s already animating the same property, and the old one stops. The new one starts from the current position, so there\'s no jump. That covers effects too: Shake Actor and Tween Actor Location both move the actor\'s location, so starting one stops the other.'),
('Destroyed Targets Are Safe', 'If the actor or widget is destroyed mid-tween, the tween is removed quietly. On Complete doesn\'t fire, so don\'t put cleanup that *must* run there.'),
('Handles', 'Every output gives you a **Handle**. Keep it in a variable if you want to [stop, pause or resume](../nodes/control.md) that tween later. You can ignore it otherwise.'),
('Stepped Ticks', 'Value nodes have a **Tick Mode** pin. **Smooth** glides every frame. **Stepped** jumps in a set number of steps (**Iterations**) and fires **On Step** at each one. Use Stepped for anything that should click: a dial, a slot reel, a countdown with a beep.'),
     ]),

dict(slug='easing', title='Easing',
     tagline='30 motion curves from one dropdown, plus your own curve if you need it.',
     gifs=[('ease-chart.gif', 'Grid of 12 dots each moving left to right with a different ease (Linear, Out Quad, Out Cubic, Out Expo, Out Back, Out Elastic, Out Bounce, In Quad, In Out Sine, In Out Back...), labelled')],
     sections=[
('Picking One', '''* **UI appearing:** Ease Out Quad or Ease Out Cubic. Fast start, soft landing.
* **UI leaving:** Ease In Quad. Soft start, quick exit.
* **Buttons and pops:** Ease Out Back. A small overshoot feels springy.
* **Something heavy landing:** Ease Out Bounce.
* **Loops and breathing:** Ease In Out Sine.
* **Progress bars:** Linear.'''),
('Overshoot Warning', 'Back and Elastic go past the end value before settling. That looks great on position and scale, but on opacity or color it can briefly go above 1 or below 0. Use a non-overshooting ease for those.'),
('All Eases', '{EASE_TABLE}'),
('Your Own Curve', 'Set Ease to **Custom Curve** and plug a **Curve Float** asset into the node\'s **Custom Curve** pin. Time and value both go 0 to 1. If the pin is empty, it falls back to Linear.'),
     ]),

dict(slug='nodes/values', title='Values',
     tagline='Tween any number, vector, color or transform. You decide where the value goes.',
     intro='Value nodes don\'t touch anything themselves. Wire **On Update**\'s Value into whatever you want: a material, a light, a camera, a variable. These are the building blocks every other node is made of.',
     families=[
dict(title='Basic Values', gif=('values-float.gif', 'Tween Float To driving a light\'s intensity, with a Print of the value'),
     nodes=['Tween Float To', 'Tween Integer To', 'Tween Vector To', 'Tween Vector2D To', 'Tween Linear Color To', 'Tween Rotator To', 'Tween Transform To']),
dict(title='Curved Values', gif=('values-bezier.gif', 'Tween Vector Bezier To moving a debug sphere along an arc, control offsets drawn'),
     nodes=['Tween Vector Bezier To', 'Tween Vector2D Bezier To']),
     ],
     see=['nodes/wave-random-flicker', 'nodes/paths']),

dict(slug='nodes/wave-random-flicker', title='Wave, Random & Flicker',
     tagline='Values that wander, jitter or stutter on their own.',
     families=[
dict(title='Wave', gif=('wave.gif', 'Tween Wave Float feeding a Sparkline/price label: wandering, then a sudden crash'),
     intro='A random walk that keeps drifting back to a resting value, with the odd sudden crash. Looks like a stock price, not a sine wave.',
     nodes=['Tween Wave Float', 'Tween Wave Integer']),
dict(title='Random', gif=('random.gif', 'Tween Random Integer rolling a number like a slot reel before landing'),
     intro='Plain jitter between From and To. No drift back, no crash.',
     nodes=['Tween Random Float', 'Tween Random Integer']),
dict(title='Flicker', gif=('flicker.gif', 'A point light flickering like a dying bulb with Tween Flicker Float, including a full dropout'),
     intro='Snaps between levels at random moments and sometimes cuts out completely. Made for broken lights and glitching UI.',
     nodes=['Tween Flicker Float', 'Tween Flicker Integer', 'Tween Flicker Vector', 'Tween Flicker Vector2D', 'Tween Flicker Color']),
     ],
     see=['recipes/flickering-light']),

dict(slug='nodes/actors', title='Actors',
     tagline='Move, rotate and scale actors with one node.',
     families=[dict(title='Actor Transform', gif=('actor-tweens.gif', 'A door sliding open (location), a turret turning (rotation), a pickup growing (scale)'),
                    nodes=['Tween Actor Location', 'Tween Actor Rotation', 'Tween Actor Scale', 'Tween Actor Location & Rotation'])],
     tips=['These start from wherever the actor is right now, so there\'s no From pin.', 'Need a curve, an orbit or a bounce? See [Paths](paths.md).', 'For a part of an actor, like a weapon mesh, use [Components](components.md).'],
     see=['nodes/components', 'nodes/paths']),

dict(slug='nodes/components', title='Components',
     tagline='The same as the actor nodes, for one part of an actor.',
     intro='Animate a weapon mesh, a turret barrel or a camera boom without moving the whole actor. Everything is relative to the component\'s parent.',
     families=[dict(title='Component Transform', gif=('component-tweens.gif', 'First-person weapon mesh recoiling back and returning with Tween Component Relative Location'),
                    nodes=['Tween Component Relative Location', 'Tween Component Relative Rotation', 'Tween Component Relative Scale', 'Tween Component Relative Location & Rotation'])],
     see=['nodes/actors', 'nodes/effects']),

dict(slug='nodes/widgets', title='Widgets',
     tagline='Fade, slide, spin and scale UMG widgets. No Widget Animation tracks.',
     intro='These animate the widget\'s render transform and opacity, so they don\'t fight the layout. A widget in a Vertical Box slides from its spot in the box and back.',
     families=[dict(title='Widget Transform', gif=('widget-tweens.gif', 'A menu panel sliding in (position), fading (opacity), a button growing (scale), an icon spinning (rotation)'),
                    nodes=['Tween Widget Position', 'Tween Widget Rotation', 'Tween Widget Scale', 'Tween Widget Opacity'])],
     tips=['Position is an offset from where the layout puts the widget. To slide in from the left, set the widget\'s render translation to (-400, 0) first, then tween to (0, 0).', 'Use Real Time for pause menus, so they still animate while the game is paused.'],
     see=['recipes/menu-slide-in', 'nodes/ui-effects']),

dict(slug='nodes/paths', title='Paths',
     tagline='Arcs, splines, orbits, spirals, magnet pulls and bounces.',
     intro='These move things along a shape instead of a straight line. Most have Actor, Component and Widget versions with the same pins.',
     families=[
dict(title='Bezier Arcs', gif=('path-bezier.gif', 'A coin flying from a chest to the HUD counter along a Bezier arc'),
     nodes=['Tween Actor Location (Bezier)', 'Tween Component Relative Location (Bezier)', 'Tween Widget Position (Bezier)']),
dict(title='Follow a Spline', gif=('path-spline.gif', 'A drone following a spline track, rotating to face along it'),
     nodes=['Tween Follow Spline Actor', 'Tween Follow Spline Component']),
dict(title='Orbit', gif=('path-orbit.gif', 'A moon orbiting a planet with a little wobble, and a UI icon orbiting a button'),
     nodes=['Tween Orbit Actor', 'Tween Orbit Component', 'Tween Orbit Widget', 'Tween Orbit Vector']),
dict(title='Spiral', gif=('path-spiral.gif', 'Soul orbs spiralling into the player when picked up'),
     nodes=['Tween Spiral To Actor', 'Tween Spiral To Component']),
dict(title='Magnet Pull', gif=('path-magnet.gif', 'An object moving A to B while its path bends toward a magnet actor placed off to the side'),
     nodes=['Tween Magnet Pull Actor', 'Tween Magnet Pull Component', 'Tween Magnet Pull Widget']),
dict(title='Ricochet', gif=('path-ricochet.gif', 'A loot item bouncing three times on the floor with shrinking bounces and spin'),
     nodes=['Tween Ricochet Actor', 'Tween Ricochet Component']),
     ],
     see=['nodes/actors', 'nodes/values']),

dict(slug='nodes/effects', title='Effects',
     tagline='Shake, Punch, Pop and Pulse. Game feel in one node.',
     intro='Each effect comes in Actor, Widget and Component versions. They start from wherever the target is and always return to it.',
     families=[
dict(title='Shake', gif=('effect-shake.gif', 'A crate shaking on hit, a health bar shaking, and the rotation shake on a camera target'),
     nodes=['Shake Actor', 'Shake Widget', 'Shake Component', 'Shake Actor Rotation', 'Shake Widget Rotation', 'Shake Component Rotation']),
dict(title='Punch', gif=('effect-punch.gif', 'An enemy knocked back and springing back to place, and a UI icon punched'),
     nodes=['Punch Actor', 'Punch Widget', 'Punch Component']),
dict(title='Pop', gif=('effect-pop.gif', 'Buttons popping bigger and back on click, a pickup popping on spawn'),
     nodes=['Pop Actor', 'Pop Widget', 'Pop Component']),
dict(title='Pulse', gif=('effect-pulse.gif', 'A "claim reward" button breathing in a loop'),
     nodes=['Pulse Actor', 'Pulse Widget', 'Pulse Component']),
     ],
     tips=['Triggering an effect a lot (every hit, every click)? Turn on **Single Capture**, or repeated triggers build on each other and the target drifts.', 'Effects and normal tweens on the same property replace each other. Shake Actor stops a running Tween Actor Location on that actor.'],
     see=['recipes/hit-feedback', 'recipes/button-hover']),

dict(slug='nodes/ui-effects', title='Text & Card Effects',
     tagline='Typewriter text, rolling numbers and card flips.',
     families=[
dict(title='Typewriter Text', gif=('typewriter.gif', 'Dialogue box typing out a line with a tick sound per character'), nodes=['Typewriter Text']),
dict(title='Counter', gif=('counter.gif', 'Score rolling up from 0 to 12,450 with a "$" prefix'), nodes=['Counter']),
dict(title='Card Flip', gif=('card-flip.gif', 'A card flipping and swapping its image at the midpoint'), nodes=['Card Flip Widget']),
     ],
     see=['recipes/score-counter']),

dict(slug='nodes/materials', title='Materials',
     tagline='Tween a scalar or color parameter on a material.',
     intro='Pass a **Dynamic Material Instance** (from Create Dynamic Material Instance) and the parameter name from your material.',
     families=[dict(title='Material Parameters', gif=('materials.gif', 'A dissolve material going 0 to 1 on a mesh, and an emissive color fading red'),
                    nodes=['Tween Material Scalar Parameter', 'Tween Material Vector Parameter'])],
     tips=['The parameter name must match exactly, including capitals.', 'For UMG images, get the image\'s dynamic material and pass that in.']),

dict(slug='nodes/control', title='Control',
     tagline='Stop, pause, resume and check running tweens.',
     intro='These are plain functions, not async nodes, so they run immediately. Most take the **Handle** you get from any tween\'s output pins.',
     sections=[('Functions', '{CONTROL_TABLE}'),
               ('Example', 'Store the Handle from **On Started** in a variable. Later, on a button press, call **Pause Tween** with it, and **Resume Tween** to continue. **Get Tween Progress** tells you how far along it is.')]),

dict(slug='cpp/cpp-api', title='C++ API',
     intro='Every node is a static function you can call from C++. Each node on these pages has a C++ example under its pin table.',
     sections=[
('The Pattern', '''Every node works the same way from C++: create it, bind its events, then activate it.

```cpp
UAsyncAction_TweenActorLocation* Action = UAsyncAction_TweenActorLocation::TweenActorLocation(
    this, TargetActor, FVector(0.f, 0.f, 300.f), 0.5f, ETweenEase::EaseOutQuad);

Action->OnComplete.AddDynamic(this, &AMyActor::HandleTweenComplete);

Action->Activate();
```

```cpp
UFUNCTION()
void AMyActor::HandleTweenComplete(FTweenHandle Handle, FVector Value)
{
}
```'''),
('Three Rules', '''* **Bind before Activate.** Activate fires On Started right away, so a delegate bound after it misses that call.
* **Handlers must be UFUNCTIONs.** These are dynamic delegates, so lambdas won't compile with AddDynamic.
* **The return value isn't a handle.** You get the `FTweenHandle` through an event's Handle parameter. Store it there.'''),
('Control From C++', 'The [Control](../nodes/control.md) functions are on `UQuickTweenBlueprintLibrary` and take the same `FTweenHandle`:\n\n```cpp\nUQuickTweenBlueprintLibrary::PauseTween(StoredHandle);\n```'),
('Module', 'Add `"QuickTween"` to your `.Build.cs` dependencies. Headers are named after the class: `AsyncAction_TweenActorLocation.h` and so on.'),
     ]),

dict(slug='cpp/settings-and-debug', title='Settings & Debug',
     gifs=[('debug-overlay.png', 'Viewport with Tween.Debug 1 on: active count, pool size, ms per tick')],
     sections=[
('Project Settings', '**Project Settings > Game > QuickTween**:\n\n| Setting | What it does |\n| --- | --- |\n| **Initial Pool Size** | How many tween slots to reserve up front. Raise it if you run hundreds of tweens at once. |\n| **Debug Overlay Enabled By Default** | Show the debug overlay without typing the command. |'),
('Console Commands', '| Command | What it does |\n| --- | --- |\n| `Tween.Debug 1` | Shows active tween count, pool size and time per tick on screen. `0` hides it. |\n| `Tween.StopAll` | Stops every tween in the world. |'),
('Performance', 'All tweens run from one tick in a single subsystem, stored as structs in a pooled array. There\'s no per-tween object or per-tween tick. If the count ever passes 10,000 in a development build, you\'ll get a warning, which almost always means a tween is being started from an On Update pin.'),
     ]),

dict(slug='recipes/button-hover', title='Button Hover & Click',
     gifs=[('recipe-button.gif', 'Hovering buttons that grow slightly, clicking one pops it')],
     sections=[
('Hover', 'On the button\'s **On Hovered**: **Tween Widget Scale** to `1.08, 1.08`, Duration `0.15`, Ease Out Quad.\n\nOn **On Unhovered**: **Tween Widget Scale** back to `1, 1`.\n\nSince a new tween on the same property replaces the old one, moving the mouse in and out fast never stutters.'),
('Click', 'On **On Clicked**: **Pop Widget**, Peak Scale Multiplier `1.15`, Duration `0.2`, with **Single Capture** on.'),
     ]),

dict(slug='recipes/menu-slide-in', title='Menu Slide-In',
     gifs=[('recipe-menu.gif', 'Pause menu: panel slides in from the left and fades, buttons pop in one after another')],
     sections=[
('Setup', 'Set the panel\'s **Render Opacity** to `0` and its render translation to `-400, 0` in the Designer.'),
('Open', 'On Construct, run two nodes at once (wire the second from the first one\'s unnamed pin):\n\n* **Tween Widget Position** to `0, 0`, Duration `0.35`, Ease Out Cubic.\n* **Tween Widget Opacity** to `1`, Duration `0.25`.\n\nTurn on **Use Real Time** on both if this is a pause menu.'),
('Stagger the Buttons', 'For each button, a **Pop Widget** with Delay `0.1`, `0.15`, `0.2` and so on. They pop in one after another.'),
('Close', '**Tween Widget Position** to `-400, 0` with Ease In Quad, then **Remove from Parent** on **On Complete**.'),
     ]),

dict(slug='recipes/hit-feedback', title='Hit Feedback',
     gifs=[('recipe-hit.gif', 'Enemy hit: shakes, gets punched back, flashes red, a damage number counts')],
     sections=[
('When Something Takes a Hit', 'Wire all of these from one event, each from the previous node\'s unnamed pin so they run together:\n\n1. **Punch Actor**, Punch Offset pointing away from the hit, Duration `0.25`.\n2. **Shake Actor**, small Amplitude, Duration `0.2`.\n3. **Tween Material Vector Parameter** on the enemy\'s dynamic material, flash color to red, Loop Mode PingPong, Loop Count 1.\n\nTurn on **Single Capture** on the punch and shake, or fast hits push the enemy further and further.'),
     ]),

dict(slug='recipes/score-counter', title='Score Counter',
     gifs=[('recipe-score.gif', 'End-of-level screen: score rolls up with a tick sound, then pops')],
     sections=[
('Roll It Up', '**Counter**: Target your score Text Block, From the old score, To the new one, Duration `1.2`, Ease Out Cubic, Prefix `"Score: "`.'),
('Then Pop', 'On **On Complete**, **Pop Widget** on the same text.'),
('A Tick Per Number', 'For a coin-counter tick, use **Tween Integer To** with Tick Mode **Stepped** and Iterations around `20`. Set the text yourself from **On Update**, and play a tick sound from **On Step**.'),
     ]),

dict(slug='recipes/flickering-light', title='Flickering Light',
     gifs=[('recipe-flicker.gif', 'Horror corridor light flickering and occasionally cutting out')],
     sections=[
('Setup', 'On Begin Play: **Tween Flicker Float**, Base Value = the light\'s intensity, Duration `10`, Loop Mode Loop, Loop Count `0`.\n\nOn **On Update**, **Set Intensity** on the light with the Value.'),
('Tune It', '* **Dropout Chance** `0.1` makes it cut out now and then.\n* **Min Step Interval** `0.03` and **Max Step Interval** `0.25` make the rhythm feel random.\n* For a colored neon sign, use **Tween Flicker Color** and set the light color instead.'),
     ]),

dict(slug='recipes/umgtoolkit-notifications', title='With UMGToolkit',
     gifs=[('recipe-umgtoolkit.gif', 'UMGToolkit Notification Feed toasts sliding in and fading out, driven by QuickTween')],
     intro='UMGToolkit\'s widgets fire events but never animate themselves. QuickTween is built to fill that gap.',
     sections=[
('Notification Feed', 'Bind **On Notification Added**: get the toast\'s slot index, set its render translation off screen, then **Tween Widget Position** back to `0, 0`.\n\nBind **On Notification Dismissed**: **Tween Widget Opacity** to `0`, then call **Remove Notification** on **On Complete**.'),
('Radial Menu Highlight', 'On **On Wedge Hovered**: **Tween Widget Scale** on **Get Wedge Widget** to `1.15`. On **On Wedge Unhovered**, back to `1`.'),
('Toggle Switch', 'When it changes, tween **Set Knob Position Normalized** with **Tween Float To** from On Update for a smooth slide.'),
     ]),

dict(slug='reference/all-nodes', title='All Nodes'),

dict(slug='help/faq', title='FAQ',
     sections=[
('Do I still need Timelines?', 'For one-off animations, no. Timelines are still good for long, hand-keyed animations with many tracks.'),
('Does it work on mobile?', 'Yes. It\'s one small runtime module with no editor dependencies, and it was built with mobile UI in mind.'),
('Does it work while the game is paused?', 'Turn on **Use Real Time** on the node. Then it ignores pause and slow motion.'),
('Can I tween many things at once?', 'Yes. Every tween runs from one central tick in pooled memory. Raise **Initial Pool Size** in Project Settings if you run hundreds at once.'),
('How is this different from Widget Animations?', 'Widget Animations are authored ahead of time in a timeline. QuickTween tweens are made at runtime from Blueprint, to any value you calculate, and work on actors and materials too.'),
('Can I use it from C++?', 'Yes, see [C++ API](../cpp/cpp-api.md).'),
     ]),

dict(slug='help/troubleshooting', title='Troubleshooting',
     sections=[
('My next node runs too early', 'You wired it from the first, unnamed pin, which fires straight away. Use **On Complete**. See [Core Concepts](../getting-started/core-concepts.md).'),
('The editor froze or memory exploded', 'A tween is being started from an **On Update** pin, so a new one starts every frame. Move it to On Complete or the unnamed pin.'),
('My shake or pop keeps growing', 'Turn on **Single Capture**. Without it, retriggering starts from the already-moved value.'),
('Nothing happens on my widget', 'Check the Target is valid and visible. Position, scale and rotation use the render transform, so the widget must be on screen to see it.'),
('My UI stops animating when I pause', 'Turn on **Use Real Time**.'),
('On Complete never fires', 'Either the target was destroyed (tweens on destroyed targets stop quietly), the tween was replaced by a newer one on the same property, or it loops forever (Loop Count 0).'),
('Opacity flashes above 1', 'You\'re using Back or Elastic ease, which overshoot. Use Ease Out Quad for opacity and color.'),
     ]),

dict(slug='help/changelog', title='Changelog',
     sections=[
('1.2', '''* Component nodes: relative location, rotation, scale and location + rotation, plus Shake Component and Punch Component.
* Path nodes: Bezier arcs, Follow Spline, Orbit, Spiral, Magnet Pull and Ricochet.
* Bezier value nodes (Vector and Vector 2D).
* Flicker nodes: Float, Integer, Vector, Vector 2D and Color.
* Rotation shakes for actors, widgets and components.
* Card Flip Widget.
* Stop All Tweens.'''),
     ]),
]

SUMMARY = [
    ('Getting Started', ['getting-started/installation', 'getting-started/first-tween', 'getting-started/core-concepts', 'easing']),
    ('Nodes', ['nodes/values', 'nodes/wave-random-flicker', 'nodes/actors', 'nodes/components', 'nodes/widgets', 'nodes/paths',
               'nodes/effects', 'nodes/ui-effects', 'nodes/materials', 'nodes/control']),
    ('Recipes', ['recipes/button-hover', 'recipes/menu-slide-in', 'recipes/hit-feedback', 'recipes/score-counter',
                 'recipes/flickering-light', 'recipes/umgtoolkit-notifications']),
    ('C++ & Settings', ['cpp/cpp-api', 'cpp/settings-and-debug']),
    ('Reference', ['reference/all-nodes']),
    ('Help', ['help/faq', 'help/troubleshooting', 'help/changelog']),
]
