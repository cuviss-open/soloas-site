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

1. Choose **SoloAS → AutoBind → Refresh project bindings** to generate interfaces for what you checked. The first run may take a while, depending on your computer. Running it again for the same project reuses the previous results, so it takes less time.
2. Choose **SoloAS → AutoBind → Compile project bindings**. Restart the editor when it finishes.
3. Use script completion to see the names and parameters of the new interfaces.

If an interface you want is missing, open **Binding declarations** on the settings page to see the collection status and why interfaces were skipped.

Keep in mind:

- After changing what is checked, or enabling or disabling native plugins or binding packs, generate, compile and restart again.
- Editor-only interfaces cannot be called in a game. Build the Game target separately before shipping.
- Before static compilation finishes, you can try out scripts in the Windows editor with dynamic bindings. Running the game and packaging require the static compile.
- References and raw pointers returned by bindings stay valid only as long as the original C++ interface says. Once C++ releases the object, a `TRawPtr` in script gives no indication; follow the original interface's rules when using it.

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

## Override C++ virtual functions in script

Want the engine or other C++ code to run your script's version when it calls a virtual function? List the functions to override in a configuration file, generate and compile, then write a method with the same name and signature in your script class.

### List the functions to override

Create `ScriptVirtualOverrides.ini` under `Config/AngelscriptAutoBind/` in your project. This example lets script classes that inherit `UActorComponent` directly override its `OnRegister` and `OnUnregister`:

```ini
[AngelscriptAutoBind.ScriptVirtualOverrides]
SchemaVersion=1
Adapters=ActorComponentHooks

[AngelscriptAutoBind.ScriptVirtualOverrides.ActorComponentHooks]
NativeClass=/Script/Engine.ActorComponent
NativeType=UActorComponent
Interfaces=
Headers=[{"root":"engine","path":"Engine/Source/Runtime/Engine/Classes/Components/ActorComponent.h","include":"Components/ActorComponent.h","module":"Engine"}]
Virtuals=["void UActorComponent::OnRegister()","void UActorComponent::OnUnregister()"]
Plugins=
```

Keep `SchemaVersion` at `1`. `Adapters` lists the names of the sections below it, separated by commas. Write one section for each C++ class to override; its name is `AngelscriptAutoBind.ScriptVirtualOverrides.` followed by the name from `Adapters`. Every section needs all six fields; leave a field empty if it has nothing to say:

| Field | What to write |
| --- | --- |
| `NativeClass` | The class whose virtual functions you override, as `/Script/ModuleName.ClassName`. The class name has no `U` or `A` prefix. |
| `NativeType` | The class's C++ type name, such as `UActorComponent`. |
| `Interfaces` | C++ interfaces to override as well, as `/Script/ModuleName.InterfaceName` without the `U` prefix, separated by commas. Leave empty if there are none. |
| `Headers` | A JSON array of the headers to include: the class itself, its C++ parent classes (except `UObject`), the interfaces, and the types used in the signatures. Each entry gives `root` (`engine` or `project`), `path` (relative to that root), `include` (its `#include` form) and `module`. |
| `Virtuals` | A JSON array of full signatures, each written as `ReturnType DeclaringClass::FunctionName(ParameterTypes)`, with ` const` at the end for const functions and no parameter names. The declaring class can be a parent class of `NativeClass` or an interface. |
| `Plugins` | The engine or project plugins that contain these classes, separated by commas. Leave empty if the class is in an engine core module. |

A section applies to script classes that inherit `NativeClass` directly, and to their script subclasses. The same C++ class can have several sections, but each must list a different `Interfaces` set.

To override virtual functions of an interface, put the interface in `Interfaces`, add its header to `Headers`, and write its functions in `Virtuals` with the interface's C++ name, for example `FName IGameFrameworkInitStateInterface::GetFeatureName() const`. The script class then implements the interface automatically. When the same C++ class has several sections and you need to pick one, list the interface after the parent class in the script class declaration: `class UMyComp : UPawnComponent, IGameFrameworkInitStateInterface`.

Then follow the steps in [Generate and compile bindings](#generate-and-compile-bindings): generate, compile and restart the editor. The generated plugin sits under your project's `Plugins/` and is maintained by AutoBind, so do not edit it. After you change anything in the configuration file, generate, compile and restart again; changing only a function body in script still uses ordinary hot reload. Keep the configuration file in the project when you package the game.

### Write the override

Make the script class inherit the C++ class directly, and write a method with the same name and parameter types as the C++ function. Adding `override` is recommended:

```angelscript
class UPresenceComponent : UActorComponent
{
    void OnRegister() override
    {
        Super::OnRegister();           // Run the original C++ implementation first.
        Print("Registered");
    }

    void OnUnregister() override
    {
        Print("Unregistering");
        Super::OnUnregister();
    }
}
```

- If the C++ function is const, the script method must be const too, for example `FName GetFeatureName() const override`. Write object parameters as the class name, such as `UGameFrameworkComponentManager Manager`.
- `Super::FunctionName(arguments)` calls the next implementation up: the parent script class's override if the parent is a script class, or the original C++ implementation if the parent is a C++ class. If an override does not call it, the original C++ implementation does not run.
- With `override`, a method whose signature matches none of the registered virtual functions fails to compile. Without `override`, it is just another method with the same name, and C++ keeps using its own implementation.

### Which implementation runs

- When C++ calls the virtual function on an instance of the script class, of one of its script subclasses, or of a Blueprint subclass, the most derived override runs. This applies to calls from the engine and other C++ code, through class or interface pointers alike. Functions without an override still run the original C++ implementation.
- Calling `Object.FunctionName()` directly in script also runs the most derived override.
- When C++ calls it from another thread, the script does not run; the original C++ implementation runs.
- If an override called from C++ hits a runtime error, such as a null pointer access, the error is logged as usual and that call runs the original C++ implementation instead.

### Supported functions

You can override public or protected virtual functions, const or not, as long as:

- every parameter is a UObject pointer (written as the class name in script), or an `FName`/`FGameplayTag` passed by value;
- the return type is `void`, `bool`, `FName` or `FGameplayTag`;
- a section registers only one function with a given name.

Not supported: reference parameters (including const references), parameters of other types (such as `bool`, numbers, `FString` or enums), returned pointers or references, private virtual functions, `final` classes and functions, pure virtual functions, templates and variadic functions.

### What errors look like

If generating or compiling fails, error messages start with `script-virtual-` and state the cause; fix them as the message says. The most common are `script-virtual-adapter-missing` (the script class inherits a C++ class listed in the configuration, but the generated plugin is not compiled yet or the editor has not restarted; or the interface set written on the script class has no matching section), `script-virtual-adapter-stale` (the configuration changed, but you have not generated, compiled and restarted again) and `script-virtual-signature-mismatch` (an `override` method matches none of the signatures in `Virtuals`).

## When an interface is missing in script

Check the following:

- The native plugin that provides it, and any binding pack you rely on, are enabled.
- **Enable AutoBind** is checked, and so is the module or plugin that contains the interface.
- Both generating and compiling succeeded, and you restarted the editor afterwards.
- Whether it is editor-only. Those interfaces are not available in a game.
- Whether **Binding declarations** gives a reason for skipping it.

Bindings are not generated automatically for a few function shapes, for example `void*` parameters, function pointers, multi-level pointers (`T**`), pointer-plus-length buffers, and returned pointers that the caller must release.

Some interfaces are already provided by [manual bindings](core-manual-bindings.md), and you can use those directly.
