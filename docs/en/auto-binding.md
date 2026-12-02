# Auto binding

Want to call a C++ interface from script without writing binding code? Use `AngelscriptAutoBind`: check engine modules, engine plugins, or your project's own C++ plugins in project settings, and it generates interfaces your scripts can call directly.

It works together with the [manual binding core](core-manual-bindings.md) and [binding packs](manual-binding-packs.md) on stock Unreal Engine + soloAS. Do not install these plugins on the UE-AS fork.

## Choose what to bind

In the editor, open **Project Settings → Plugins → AutoBind**. The plugin is enabled by default, and **Enable AutoBind** on this page starts checked. Uncheck it to turn automatic bindings off; manual bindings keep working.

There are three groups of options below it. In a new project nothing is checked at first, so check what you need:

- **Engine core modules**: checked or cleared as one group.
- **Engine plugins**: checked one by one.
- **Project plugins**: your project's own C++ plugins, checked one by one.

If you are not sure which engine plugins to check, click **Apply engine core preset**. It replaces the **Engine plugins** selection with a common set, and you can uncheck the ones you do not use. The other two groups stay as they are.

These checkboxes only decide what interfaces are generated for. Engine plugins you use must also be enabled in the **Plugins** window.

Your choices are saved in the project's `Config/DefaultAngelscriptAutoBind.ini`. To change them later, come back to this settings page; do not edit the generated code.

## Generate and compile bindings

1. Choose **SoloAS → AutoBind → Refresh project bindings** to generate interfaces for what you checked. The first run may take a while, depending on your computer.
2. Choose **SoloAS → AutoBind → Compile project bindings**. Restart the editor when it finishes.
3. Use script completion to see the names and parameters of the new interfaces.

If an interface you want is missing, open **Binding declarations** on the settings page to see the collection status and why interfaces were skipped.

Keep in mind:

- After changing what is checked, or enabling or disabling native plugins or binding packs, generate, compile and restart again.
- Editor-only interfaces cannot be called in a game. Build the Game target separately before shipping.
- Before static compilation finishes, you can try out scripts in the Windows editor with dynamic bindings. Running the game and packaging require the static compile.

**Example: use a C++ type from your project in script**

Say your project has an enabled plugin called `MatchRules` with a runtime module of the same name. Its public header provides a plain C++ struct, without `USTRUCT` or `UFUNCTION`:

```cpp
#pragma once
#include "CoreMinimal.h"

struct FMatchScore
{
    int32 Value = 0;
    int32 Read() const { return Value; }
};
```

Check `MatchRules` under **Project plugins** in settings, then generate, compile and restart. Now create an `.as` file in your project's `Script/` directory and use the struct directly, with no binding code of your own:

```angelscript
int ReadMatchScore()
{
    FMatchScore Original;
    Original.Value = 7;
    FMatchScore Copy = Original;
    Copy.Value = 9;
    return Original.Read();
}
```

Call `ReadMatchScore()` from game logic and you get `7`. `Copy` is a separate copy, so setting it to `9` does not change `Original`.

## When an interface is missing in script

Check the following:

- The native plugin that provides it, and any binding pack you rely on, are enabled.
- **Enable AutoBind** is checked, and so is the module or plugin that contains the interface.
- Both generating and compiling succeeded, and you restarted the editor afterwards.
- Whether it is editor-only. Those interfaces are not available in a game.
- Whether **Binding declarations** gives a reason for skipping it.

Some interfaces are already provided by [manual bindings](core-manual-bindings.md), and you can use those directly.
