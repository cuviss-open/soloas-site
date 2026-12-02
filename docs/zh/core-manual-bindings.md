# 手工绑定核心

`AngelscriptManualBindCore` 让脚本直接使用动态类型、智能指针、异步、多线程。

## FAny：保存并读取不同类型的值

把 `FAny` 当作可以装数字、字符串、结构体或对象引用的盒子。取出时使用原来的类型，并检查是否成功。

```angelscript
FAny Value;
Value.SetValue(37);                 // 放入整数。
int Number = 0;
bool Found = Value.GetValue(Number); // 按整数取出；成功时为 true。
Value.Reset();                      // 清空盒子。
Value.SetValue(FString("Hello"));    // 再放入另一种类型。
```

- **生命周期**：把 UObject 放进 `FAny`，默认只存弱引用，不会让对象一直存活，`SetValue` 和对象的 `ToFAny()` 都是这样。需要保住对象时，用 `SetStrongObject` 或 `ToFAny(true)`。

## 指针：三大智能指针+裸指针

- `TSharedPtr<T>`：多个地方要共享数据时使用。
- `TWeakPtr<T>`：只想记住它、又不想阻止它被清理时使用；需要时先 `Pin()`，再检查 `IsValid()`。
- `TUniquePtr<T>`：数据只交给一个地方负责时使用，通过 `MoveAssignFrom()` 转交。
- `TRawPtr<T>`：一般只用来承接绑定 API 给出的裸指针，建议不要主动使用。它不会替你保留数据，用前要检查 `IsValid()`。

和蓝图对象引用一样，指针可能为空。先检查，再取值。尖括号里填数据类型，下例用的是 `int`。

```angelscript
TSharedPtr<int> Owner;
Owner.Emplace(31);                    // 创建一个保存 31 的引用。
TWeakPtr<int> Weak(Owner);             // 记住它，但不负责保留它。
TSharedPtr<int> Pinned = Weak.Pin();   // 尝试取得仍然可用的引用。
if (Pinned.IsValid())                 // 确认有值后才能读取。
    Print(f"{Pinned.Get()}");
```

```angelscript
int ReadNumber(TRawPtr<int> Value)
{
    // 调用方提供引用；为空时使用默认值。
    return Value.IsValid() ? Value.Get() : 0;
}
```

## 异步与多线程：自由书写异步任务、简单调度多线程并行

### 异步：TTask

- 用 `TTask<T>` 发起后台任务，`T` 是返回值类型，没有返回值用 `FVoid`。`FTask` 是不带类型的任务句柄，可由 `ToFTask()` 得到。
- 以下成员放在同一个 `UObject` 脚本类中。先准备一个带参数、有返回值，且不访问 Actor、组件或 UI 的计算函数：

```angelscript
TTask<int> Pending;
UFUNCTION(Meta = (BlueprintThreadSafe))
int SumSquares(FString Tag, int Count)
{
    int Sum = 0;                       // 只处理传入的参数。
    for (int I = 1; I <= Count; ++I) Sum += I * I;
    return Sum;                        // 返回值由任务保存。
}
```

- 在游戏线程中发起任务，不等待它完成。参数必须是变量，不能直接写字面量：

```angelscript
void Start()
{
    if (Pending.IsValid() && !Pending.IsCompleted()) return;
    // 上一个任务完成后，才发起下一次计算。
    FString Tag = "Report";
    int Count = 1000;
    Pending = TTask<int>("SumSquares", FTaskControlInfo(), this, n"SumSquares", Tag, Count);
}
```

- 之后在游戏线程的 Tick 等位置检查，完成后通过 `ToFTask().GetResult()` 取出返回值：

```angelscript
void CheckResult()
{
    if (!Pending.IsValid() || !Pending.IsCompleted()) return;
    int Result = 0;
    if (Pending.ToFTask().GetResult().GetValue(Result))
        Print(f"{Result}");            // 完成后再更新游戏中的表现。
    Pending = TTask<int>();            // 清掉记录，避免重复处理。
}
```

- 后台只做计算；操作 Actor、组件和 UI 留在游戏线程。`BlueprintThreadSafe` 标记不会自动让这些操作变安全。
- 让这个计算对象一直保留到任务结束。
- 不要在游戏线程用 `Wait()` 等待耗时计算。

### 多线程：ParallelFor

- 把 N 次互不相关的计算分给多个线程。`FParallelForControlInfo` 里 `Num` 是调用次数，`MinBatchSize` 是每批至少多少次。
- 计算函数的第一个参数是下标（`ParallelFor` 的 `bFirstParamIsIndex` 传 `true`），每次调用只处理自己的下标，不要读写别的下标的数据。
- `ParallelFor` 会等全部调用完成才返回；在游戏线程里直接调用会等到算完，耗时长的计算放到后台任务里调用。

```angelscript
TArray<int> Squares;
UFUNCTION(Meta = (BlueprintThreadSafe))
void Square(int32 Index)               // 第一个参数是下标。
{
    Squares[Index] = Index * Index;    // 每次只写自己的下标。
}
void RunParallel()
{
    Squares.SetNum(1000);
    FParallelForControlInfo Control;
    Control.Num = 1000;                // 调用 1000 次，下标 0 到 999。
    Control.MinBatchSize = 50;         // 每批至少 50 次。
    ParallelFor("Square", Control, this, n"Square", true);
}
```

## 原生委托

脚本可绑定 UE 原生单播和多播委托：用 `BindUFunction`、`AddUFunction` 绑定现有 UFunction，也可用 `BindLambda`、`AddLambda` 注册回调。

## 常用 UE 手工绑定

| 能力组 | 脚本可用功能 |
| --- | --- |
| 对象与反射 | 在脚本中使用 `UObject`、`FProperty`、`FObjectKey` 和数据校验上下文。 |
| Engine | 使用 Actor、World、碰撞和常见引擎对象接口。 |
| 动画 | 访问动画实例和常用动画数据。 |
| GameplayTags 与 GameplayTasks | 使用 Gameplay Tags、标签查询和 Gameplay Tasks。 |
| AI 与导航 | 读取 AI 感知数据并调用导航查询。 |
| UI（UMG） | 操作 UMG 控件和控件树。 |
| 资产查询 | 查找项目资产并读取其元数据。 |

## 查找接口与常见用法

用脚本代码补全查看可用接口的名字和参数。缺少的接口可以通过[自动绑定](auto-binding.md)选择。

### 数据表行类型

手工绑定核心提供 `UDataTable.ChangeRowStruct`。为新建的空数据表指定行类型时，请在导入行之前显式调用它，例如 `Table.ChangeRowStruct(FScoreRow.Get())`，其中 `FScoreRow` 是你的脚本行结构体。`RowStruct` 属性仍是只读的；这个方法不会转换已有行，因此不要对已有行的数据表调用它。

### Gameplay Tag 事件句柄

在脚本类中保存句柄时，声明为临时属性，重启后重新注册：

```angelscript
UPROPERTY(Transient)
FDelegateHandle Handle;
```

启用 Gameplay Abilities 绑定包后，将注册时返回的句柄交还给取消订阅接口：

```angelscript
FOnGameplayEffectTagCountChanged_Dynamic Delegate;
Delegate.BindUFunction(Receiver, n"OnTagChanged");
FDelegateHandle Handle = Component.RegisterGameplayTagEvent(Tag, Delegate);
Component.UnregisterGameplayTagEvent(Tag, Handle);
Handle.Reset();
```

`Receiver` 的 `OnTagChanged` 是接收标签和计数的 `UFUNCTION`。`IsValid()` 不代表订阅仍在；`Reset()` 只清空句柄，不会取消订阅。
