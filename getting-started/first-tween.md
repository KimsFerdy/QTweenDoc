# Your First Tween

![Your First Tween](../docs-assets/first-tween-graph.png)

This fades a widget in when it appears. It takes about two minutes.

![The result](../docs-assets/first-tween-result.gif)

## 1. Start Invisible

Open your Widget Blueprint, select the panel you want to fade in, and set its **Render Opacity** to `0` in the Details panel.

## 2. Add the Node

In the Graph, from **Event Construct**, right-click and add **Tween Widget Opacity**.

* **Target**: your panel.
* **To**: `1`.
* **Duration**: `0.3`.
* **Ease**: leave it on Ease Out Quad.

## 3. Play

Press Play. The panel fades in. That's a tween.

## 4. Do Something After

Drag from **On Complete** and add another node, say **Pop Widget** on a button inside the panel. It runs after the fade finishes.

Don't use the first, unnamed exec pin for this. That one fires straight away, not at the end. [Core Concepts](core-concepts.md) explains why.

## Next

* [Core Concepts](core-concepts.md): the pins every node shares.
* [Recipes](../recipes/button-hover.md): ready-made effects.
