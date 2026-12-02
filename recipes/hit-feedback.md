# Hit Feedback

![Hit Feedback](../docs-assets/recipe-hit.gif)

## When Something Takes a Hit

Wire all of these from one event, each from the previous node's unnamed pin so they run together:

1. **Punch Actor**, Punch Offset pointing away from the hit, Duration `0.25`.
2. **Shake Actor**, small Amplitude, Duration `0.2`.
3. **Tween Material Vector Parameter** on the enemy's dynamic material, flash color to red, Loop Mode PingPong, Loop Count 1.

Turn on **Single Capture** on the punch and shake, or fast hits push the enemy further and further.
