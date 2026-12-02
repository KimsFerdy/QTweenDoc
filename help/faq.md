# FAQ

## Do I still need Timelines?

For one-off animations, no. Timelines are still good for long, hand-keyed animations with many tracks.

## Does it work on mobile?

Yes. It's one small runtime module with no editor dependencies, and it was built with mobile UI in mind.

## Does it work while the game is paused?

Turn on **Use Real Time** on the node. Then it ignores pause and slow motion.

## Can I tween many things at once?

Yes. Every tween runs from one central tick in pooled memory. Raise **Initial Pool Size** in Project Settings if you run hundreds at once.

## How is this different from Widget Animations?

Widget Animations are authored ahead of time in a timeline. QuickTween tweens are made at runtime from Blueprint, to any value you calculate, and work on actors and materials too.

## Can I use it from C++?

Yes, see [C++ API](../cpp/cpp-api.md).
