# Score Counter

![Score Counter](../docs-assets/recipe-score.gif)

## Roll It Up

**Counter**: Target your score Text Block, From the old score, To the new one, Duration `1.2`, Ease Out Cubic, Prefix `"Score: "`.

## Then Pop

On **On Complete**, **Pop Widget** on the same text.

## A Tick Per Number

For a coin-counter tick, use **Tween Integer To** with Tick Mode **Stepped** and Iterations around `20`. Set the text yourself from **On Update**, and play a tick sound from **On Step**.
