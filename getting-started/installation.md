# Installation

![Installation](../docs-assets/install-search.png)

## From Fab

1. In the **Epic Games Launcher**, open **Fab Library** and find **QuickTween**.
2. Click **Install to Engine** and pick your engine version.
3. In your project, open **Edit > Plugins**, search **QuickTween**, tick it, and restart.

## Check It Worked

Right-click in any Blueprint graph and type **Tween**. You should see a **QuickTween** category with Values, Actor, Component, Widget, Effects, Material and Control under it.

## From C++

Add the module to your `.Build.cs`:

```csharp
PublicDependencyModuleNames.Add("QuickTween");
```

Then see [C++ API](../cpp/cpp-api.md).

## Next

[Your First Tween](first-tween.md).
