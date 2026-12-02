# 核心扩展

## UE 接口

- AS 支持继承 C++、AS、蓝图接口。
- 编辑器脚本支持新建接口，蓝图可以继承 AS 建立的接口。

```angelscript
interface IDamageSource
{
    int ComputeDamage(int Value);     // 约定大家都能接收的调用。
}
class UReceiver : UObject, IDamageSource
{
    UFUNCTION(BlueprintOverride)
    int ComputeDamage(int Value) { return Value + 17; } // 实现这个调用。
}
```

```angelscript
IDamageSource Target = Cast<IDamageSource>(Object); // Object 是已有对象引用。
if (Target != nullptr)
    Print(f"{Target.ComputeDamage(5)}");             // 通过接口调用。
```

- 接口里的方法不用写 `UFUNCTION`，会自动注册为蓝图事件：蓝图可以调用，也可以在蓝图中实现。需要纯函数（蓝图中没有执行引脚，只用于取值）时写 `UFUNCTION(BlueprintPure)`。
- 在类中实现接口方法时，使用 `UFUNCTION(BlueprintOverride)`。没有默认方法体的方法必须实现，否则脚本无法编译。
- 带默认方法体的接口方法，类可以不重写，直接使用默认实现；修改默认方法体支持软重载。
- 修改接口签名、增删接口方法或改变继承关系后，重启编辑器。
- 使用脚本接口的项目可以打包；生成预编译数据时，请同时保留生成的核心扩展配套文件，并按[项目打包](packaging.md)检查交付包。

## 蓝图继承

- 脚本可以继承蓝图父类。

在 **Project Settings → Plugins → SoloAS Core Extensions** 的 **Blueprint Classes** 中添加一项：**Name** 填脚本使用的名字（例如 `BP_Enemy`），**Asset** 选择蓝图父类。修改后重启编辑器。

脚本只用名字：

```angelscript
class UEnemy : BP_Enemy
{
    UFUNCTION(BlueprintOverride)
    void OnBlueprintDeath() {}        // 覆盖 C++ 中声明的蓝图事件。
}
```

脚本可以调用蓝图函数；覆写仅支持 C++ 声明为 `BlueprintImplementableEvent` 或 `BlueprintNativeEvent` 的事件，不能覆写纯蓝图函数。也可以用 `CallBlueprint`、`SetBlueprintProperty`、`GetBlueprintProperty` 调用已有蓝图对象的函数和变量。蓝图继承脚本类时，编辑器会在脚本父类重载后更新蓝图子类。

## 蓝图结构体

在 **Project Settings → Plugins → SoloAS Core Extensions** 的 **Blueprint Structs** 中添加一项：**Name** 填脚本使用的名字，**Asset** 选择用户创建的蓝图结构体。重启编辑器后，即可在 AngelScript 中将它用作类型和字段。

嵌套使用的蓝图结构体也要逐个登记；修改已被脚本使用的结构体后重启编辑器。

## 原生事件的父类实现

在脚本中重写有原生实现的事件时，可以在对应的重写方法内使用 `Super::事件名(参数)` 调用父类实现，保留其默认行为。

## 委托和容器算法的 lambda

使用显式捕获指定变量。按值捕获写类型和变量名；之后修改原变量，不会改变捕获的值。

- 委托：动态和原生委托都能绑定 lambda，单个回调用 `BindLambda`，多播事件用 `AddLambda`。不需要捕获变量时写 `[]`。委托 lambda 不支持 `[this]`、引用捕获、捕获初始化或嵌套 lambda。

```angelscript
int Number = 17;
FString Text = "Ready";
FTimerDynamicDelegate Timer;
Timer.BindLambda([int Number, FString Text]() {
    Print(f"{Text}: {Number}");        // 使用绑定时保存的值。
});
System::SetTimer(Timer, 0.1f, false);   // 稍后执行一次。
```

容器算法可以直接用 lambda 表达排序或筛选条件：

- 排序：数组用 `Sort`、`StableSort`，映射用 `KeySort`、`ValueSort`。
- 查找与判断：数组用 `FindByPredicate`、`FindLastByPredicate`、`IndexOfByPredicate`、`ContainsByPredicate`。
- 过滤与删除：使用 `FilterByPredicate`、`RemoveAll`、`RemoveAllSwap`。

集合及映射也支持 `FilterByPredicate`。这些算法同步执行。可以使用空捕获 `[]`、显式值捕获和局部变量的显式引用捕获（如 `[int& Count]`）；在 UObject 脚本类的实例方法中还可使用 `[this]`。不支持 `[&]`、捕获初始化或嵌套 lambda。

```angelscript
TArray<int> Values;
Values.Add(3);
Values.Add(1);
Values.Add(2);
int Direction = -1;
// 捕获 Direction；为 -1 时从大到小排。
Values.Sort([int Direction](int A, int B) { return Direction * A < Direction * B; });
```

筛选符合条件的元素：

```angelscript
int Minimum = 2;
TArray<int> Matching = Values.FilterByPredicate([int Minimum](int Value) { return Value >= Minimum; });
```

## 删除脚本类的回收

重载后，已删除且没有存活实例的脚本类会自动回收；仍有存活实例的类会保留。

## 按需关闭功能

以上能力默认开启，插件默认配置位于 `Config/Engine.ini`。修改开关后需重启编辑器；涉及脚本接口、蓝图结构体、蓝图继承或带捕获 lambda 的配置变更，还需为 Game/cook 重新生成绑定和预编译缓存。也可以只关闭带捕获的 lambda，在项目 `Config/DefaultEngine.ini` 中写：

```ini
[SoloASCoreExtensions]
bEnableExplicitCaptureLambda=false
```

脚本接口、蓝图结构体、蓝图继承和已删除脚本类回收分别由 `bEnableScriptInterfaces`、`bEnableBlueprintStructs`、`bEnableBlueprintInheritance` 和 `bEnableRemovedScriptClassReclamation` 独立控制。
