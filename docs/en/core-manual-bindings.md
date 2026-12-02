# Manual binding core

`AngelscriptManualBindCore` gives scripts dynamic types, smart pointers, async and multithreading.

## FAny: store and retrieve values of different types

Think of `FAny` as a box for a number, string, struct or object reference. Read it back using the original type and check whether it succeeded.

```angelscript
FAny Value;
Value.SetValue(37);                 // Store an integer.
int Number = 0;
bool Found = Value.GetValue(Number); // Read an integer; true means success.
Value.Reset();                      // Empty the box.
Value.SetValue(FString("Hello"));    // Store a different type next.
```

- **Lifetime**: putting a UObject into an `FAny` stores only a weak reference by default, which does not keep the object alive; this applies to both `SetValue` and `ToFAny()` on the object. To keep it alive, use `SetStrongObject` or `ToFAny(true)`.

## Pointers: the three smart pointers plus raw pointers

- `TSharedPtr<T>`: use it to share data between several places.
- `TWeakPtr<T>`: use it to remember the data without keeping it alive; call `Pin()`, then check `IsValid()` when you need it.
- `TUniquePtr<T>`: use it when one place is responsible for the data, and hand it over with `MoveAssignFrom()`.
- `TRawPtr<T>`: generally use it only to receive a raw pointer from a bound API; avoid using it otherwise. It does not retain the data for you; check `IsValid()` before using it.

As with Blueprint object references, a pointer can be empty. Check it before reading its value. The angle brackets hold the data type, such as `int` in the example.

```angelscript
TSharedPtr<int> Owner;
Owner.Emplace(31);                    // Create a reference holding 31.
TWeakPtr<int> Weak(Owner);             // Remember it without retaining it.
TSharedPtr<int> Pinned = Weak.Pin();   // Try to get a reference that is still usable.
if (Pinned.IsValid())                 // Read only when a value is available.
    Print(f"{Pinned.Get()}");
```

```angelscript
int ReadNumber(TRawPtr<int> Value)
{
    // The caller supplies the reference; use a default if it is empty.
    return Value.IsValid() ? Value.Get() : 0;
}
```

## Async and multithreading: write async tasks freely and schedule parallel threads simply

### Async: TTask

- Use `TTask<T>` to start a background task; `T` is the return type, or `FVoid` when there is none. `FTask` is the untyped task handle, obtained with `ToFTask()`.
- Put the following members in the same `UObject` script class. First, prepare a computation function with a parameter and a return value that does not access actors, components or UI:

```angelscript
TTask<int> Pending;
UFUNCTION(Meta = (BlueprintThreadSafe))
int SumSquares(FString Tag, int Count)
{
    int Sum = 0;                       // Work only on the passed-in parameters.
    for (int I = 1; I <= Count; ++I) Sum += I * I;
    return Sum;                        // The task stores the return value.
}
```

- Start the task on the game thread without waiting for completion. Arguments must be variables, not literals:

```angelscript
void Start()
{
    if (Pending.IsValid() && !Pending.IsCompleted()) return;
    // Start another computation only after the previous one has finished.
    FString Tag = "Report";
    int Count = 1000;
    Pending = TTask<int>("SumSquares", FTaskControlInfo(), this, n"SumSquares", Tag, Count);
}
```

- Later, check from the game thread, for example in Tick, and read the return value through `ToFTask().GetResult()` once it is complete:

```angelscript
void CheckResult()
{
    if (!Pending.IsValid() || !Pending.IsCompleted()) return;
    int Result = 0;
    if (Pending.ToFTask().GetResult().GetValue(Result))
        Print(f"{Result}");            // Update the game presentation after completion.
    Pending = TTask<int>();            // Clear the record to avoid handling it twice.
}
```

- Keep background work to computation. Access actors, components and UI on the game thread. The `BlueprintThreadSafe` marker does not make those operations safe automatically.
- Keep the computation object alive until its task finishes.
- Avoid `Wait()` on the game thread for lengthy work.

### Multithreading: ParallelFor

- Split N independent computations across several threads. In `FParallelForControlInfo`, `Num` is the number of calls and `MinBatchSize` is the minimum number of calls per batch.
- The computation function takes the index as its first parameter (pass `true` for `bFirstParamIsIndex`); each call handles only its own index and must not read or write another index's data.
- `ParallelFor` returns only after every call has finished, so calling it directly on the game thread waits for the whole computation; call it from a background task for lengthy work.

```angelscript
TArray<int> Squares;
UFUNCTION(Meta = (BlueprintThreadSafe))
void Square(int32 Index)               // The first parameter is the index.
{
    Squares[Index] = Index * Index;    // Write only to your own index.
}
void RunParallel()
{
    Squares.SetNum(1000);
    FParallelForControlInfo Control;
    Control.Num = 1000;                // 1000 calls, indices 0 to 999.
    Control.MinBatchSize = 50;         // At least 50 calls per batch.
    ParallelFor("Square", Control, this, n"Square", true);
}
```

## Native delegates

Scripts can bind native UE single-cast and multicast delegates with `BindUFunction` or `AddUFunction`, and can register callbacks with `BindLambda` or `AddLambda`.

## Common manual UE bindings

| Area | Script access |
| --- | --- |
| Objects and reflection | Use `UObject`, `FProperty`, `FObjectKey` and data validation contexts from script. |
| Engine | Use Actor, World, collision and common engine object APIs. |
| Animation | Access animation instances and common animation data. |
| GameplayTags and GameplayTasks | Use Gameplay Tags, tag queries and Gameplay Tasks. |
| AI and navigation | Read AI stimulus data and call navigation queries. |
| UI (UMG) | Work with UMG widgets and widget trees. |
| Asset lookup | Find assets and read their metadata. |

## Finding APIs and common usage

Use script code completion to see the names and parameters of available APIs. You can select missing APIs with [auto binding](auto-binding.md).

### Data table row types

The manual binding core supplies `UDataTable.ChangeRowStruct`. To set the row type of a new, empty data table, call it explicitly before importing rows, for example `Table.ChangeRowStruct(FScoreRow.Get())`, where `FScoreRow` is your script row struct. The `RowStruct` property remains read-only. This method does not convert existing rows, so do not call it on a table that already contains rows.

### Gameplay Tag event handles

To store a handle in a script class, declare it as a transient property and register again after restarting:

```angelscript
UPROPERTY(Transient)
FDelegateHandle Handle;
```

With the Gameplay Abilities binding pack enabled, pass the handle returned by registration back to the unsubscribe API:

```angelscript
FOnGameplayEffectTagCountChanged_Dynamic Delegate;
Delegate.BindUFunction(Receiver, n"OnTagChanged");
FDelegateHandle Handle = Component.RegisterGameplayTagEvent(Tag, Delegate);
Component.UnregisterGameplayTagEvent(Tag, Handle);
Handle.Reset();
```

The `Receiver` has an `OnTagChanged` `UFUNCTION` taking a tag and count. `IsValid()` does not mean the subscription still exists; `Reset()` clears the handle without unsubscribing.
