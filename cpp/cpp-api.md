# C++ API

Every node is a static function you can call from C++. Each node on these pages has a C++ example under its pin table.

## The Pattern

Every node works the same way from C++: create it, bind its events, then activate it.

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
```

## Three Rules

* **Bind before Activate.** Activate fires On Started right away, so a delegate bound after it misses that call.
* **Handlers must be UFUNCTIONs.** These are dynamic delegates, so lambdas won't compile with AddDynamic.
* **The return value isn't a handle.** You get the `FTweenHandle` through an event's Handle parameter. Store it there.

## Control From C++

The [Control](../nodes/control.md) functions are on `UQuickTweenBlueprintLibrary` and take the same `FTweenHandle`:

```cpp
UQuickTweenBlueprintLibrary::PauseTween(StoredHandle);
```

## Module

Add `"QuickTween"` to your `.Build.cs` dependencies. Headers are named after the class: `AsyncAction_TweenActorLocation.h` and so on.
