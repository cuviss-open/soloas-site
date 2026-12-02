# Core extensions

## UE interfaces

- AS can inherit C++, AS and Blueprint interfaces.
- Editor scripts can create new interfaces, and Blueprints can inherit interfaces created in AS.

```angelscript
interface IDamageSource
{
    int ComputeDamage(int Value);     // Define the call everyone can receive.
}
class UReceiver : UObject, IDamageSource
{
    UFUNCTION(BlueprintOverride)
    int ComputeDamage(int Value) { return Value + 17; } // Implement the call.
}
```

```angelscript
IDamageSource Target = Cast<IDamageSource>(Object); // Object is an existing reference.
if (Target != nullptr)
    Print(f"{Target.ComputeDamage(5)}");             // Call through the interface.
```

- Interface methods need no `UFUNCTION`; they are registered as Blueprint events automatically, so Blueprints can call and implement them. Add `UFUNCTION(BlueprintPure)` for a pure function (no execution pins in Blueprints; used to read values).
- Use `UFUNCTION(BlueprintOverride)` when implementing an interface method in a class. You must implement methods that have no default body, or the script will not compile.
- Methods with a default body may be left unimplemented; the class then uses the default. Changing a default method body supports soft reload.
- Restart the editor after changing interface signatures, adding or removing methods, or changing inheritance.
- Projects using script interfaces can be packaged. Keep the generated core extension companion files with the precompiled data, and check the delivered package as described in [Packaging](packaging.md).

## Blueprint inheritance

- A script can inherit a Blueprint parent.

Under **Project Settings → Plugins → SoloAS Core Extensions**, add an entry to **Blueprint Classes**. Enter the script name (for example, `BP_Enemy`) in **Name** and select the Blueprint parent in **Asset**. Restart the editor after changing it.

The script uses only the name:

```angelscript
class UEnemy : BP_Enemy
{
    UFUNCTION(BlueprintOverride)
    void OnBlueprintDeath() {}        // Override a Blueprint event declared in C++.
}
```

Scripts can call Blueprint functions. Overrides are limited to events declared in C++ as `BlueprintImplementableEvent` or `BlueprintNativeEvent`; pure Blueprint functions cannot be overridden. You can also use `CallBlueprint`, `SetBlueprintProperty` and `GetBlueprintProperty` to call functions and access variables on an existing Blueprint object. When a Blueprint inherits a script class, the editor updates the Blueprint subclass after the script parent reloads.

## Blueprint structs

Under **Project Settings → Plugins → SoloAS Core Extensions**, add an entry to **Blueprint Structs**. Enter the script name in **Name** and select the user-created Blueprint struct in **Asset**. Restart the editor, then use it as a type or field in AngelScript. Register nested Blueprint structs separately. Restart the editor after changing the configuration or a struct used by scripts.

## Call the parent implementation of native events

When overriding an event with a native implementation, call `Super::EventName(arguments)` inside the matching script override to retain the parent's default behavior.

## Lambdas for delegates and container algorithms

Use explicit captures to select variables. For value captures, write the type and name; changing the original variable later does not change the captured value.

- Delegates: both dynamic and native delegates accept lambdas. Use `BindLambda` for a single callback and `AddLambda` for a multicast event. Use `[]` when no variables are needed. Delegate lambdas do not support `[this]`, reference captures, capture initializers or nested lambdas.

```angelscript
int Number = 17;
FString Text = "Ready";
FTimerDynamicDelegate Timer;
Timer.BindLambda([int Number, FString Text]() {
    Print(f"{Text}: {Number}");        // Use the values saved when binding.
});
System::SetTimer(Timer, 0.1f, false);   // Run once later.
```

Use a lambda to express the condition for a container operation:

- Sorting: `Sort` and `StableSort` for arrays; `KeySort` and `ValueSort` for maps.
- Lookup and checks: `FindByPredicate`, `FindLastByPredicate`, `IndexOfByPredicate` and `ContainsByPredicate` for arrays.
- Filtering and removal: `FilterByPredicate`, `RemoveAll` and `RemoveAllSwap`.

Sets and maps also support `FilterByPredicate`. These algorithms run synchronously. They accept `[]`, explicit value captures and explicit references to local variables, such as `[int& Count]`. Instance methods of UObject script classes also support `[this]`. `[&]`, capture initializers and nested lambdas are unsupported.

```angelscript
TArray<int> Values;
Values.Add(3);
Values.Add(1);
Values.Add(2);
int Direction = -1;
// Capture Direction; -1 sorts from largest to smallest.
Values.Sort([int Direction](int A, int B) { return Direction * A < Direction * B; });
```

Filter elements that match a condition:

```angelscript
int Minimum = 2;
TArray<int> Matching = Values.FilterByPredicate([int Minimum](int Value) { return Value >= Minimum; });
```

## Reclaim removed script classes

After reload, removed script classes with no live instances are reclaimed automatically; classes with live instances are retained.

## Turn features off as needed

These features are on by default; plugin defaults are in `Config/Engine.ini`. Restart the editor after changing a switch. Changes to script interfaces, Blueprint structs, Blueprint inheritance or capturing lambdas also require regenerated bindings and precompiled caches for Game/cook. To turn off only lambdas with captures, add this to the project's `Config/DefaultEngine.ini`:

```ini
[SoloASCoreExtensions]
bEnableExplicitCaptureLambda=false
```

Script interfaces, Blueprint structs, Blueprint inheritance and removed script class reclamation are controlled independently by `bEnableScriptInterfaces`, `bEnableBlueprintStructs`, `bEnableBlueprintInheritance` and `bEnableRemovedScriptClassReclamation`, respectively.
