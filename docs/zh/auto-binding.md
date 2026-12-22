# 自动绑定

想在脚本里调用某个 C++ 接口，又不想自己写绑定代码？用 `AngelscriptAutoBind`：在项目设置里勾选引擎模块、引擎插件或项目自己的 C++ 插件，它会生成脚本可以直接调用的接口。

它和[手工绑定核心](core-manual-bindings.md)、[绑定包](manual-binding-packs.md)搭配使用，用于原版 Unreal Engine + soloAS。使用 UE-AS fork 时不要安装这些插件。

## 勾选要绑定的内容

在编辑器中打开 **Project Settings → Plugins → AutoBind**。插件默认启用，页面上的 **Enable AutoBind** 也默认勾选。取消勾选就关闭了自动绑定，手工绑定照常可用。

下面有三组选项，新项目里一开始都没有勾选，需要用哪个就勾哪个：

- **Engine core modules**：引擎核心模块，只能整组勾选或取消。
- **Engine plugins**：引擎插件，逐个勾选。
- **Project plugins**：项目自己的 C++ 插件，逐个勾选。

不确定引擎插件该勾哪些时，点 **Apply engine core preset**。它会把 **Engine plugins** 这一组换成一套常用的选择，你可以再去掉用不到的；另外两组保持原样。

这里的勾选只决定为哪些内容生成接口。要用的引擎插件，还得在 **Plugins** 窗口里启用。

勾选结果保存在项目的 `Config/DefaultAngelscriptAutoBind.ini` 里。以后要改，回到这个设置页改就行，不要去改生成出来的代码。

## 生成和编译绑定

1. 选择 **SoloAS → AutoBind → Refresh project bindings**，按当前勾选生成接口。第一次生成可能要等一段时间，快慢取决于电脑配置。同一个项目再次生成时，会复用上一次的结果，用时更短。
2. 选择 **SoloAS → AutoBind → Compile project bindings**。编译完成后重启编辑器。
3. 在脚本里用代码补全查看新接口的名字和参数。

找不到想要的接口时，打开设置页的 **Binding declarations**，可以看到采集状态，以及接口被跳过的原因。

以下几点需要留意：

- 改了勾选，或者启用、停用了原生插件或绑定包，要重新生成、编译并重启。
- 只供编辑器使用的接口不能在游戏里调用。发布前请单独构建一次 Game 目标。
- 静态编译完成前，可以在 Windows 编辑器里先靠动态绑定试写脚本；游戏运行和打包必须用静态编译的结果。
- 绑定返回的引用和裸指针，有效期由原 C++ 接口决定。对象被 C++ 释放后，脚本里的 `TRawPtr` 不会提示失效，请按原接口的约定使用。

**示例：在脚本里使用项目的 C++ 类型**

假设项目启用了一个叫 `MatchRules` 的插件，里面有个同名的运行时模块。它在公开头文件里提供了一个普通的 C++ 结构体，没有加 `USTRUCT` 或 `UFUNCTION`：

```cpp
#pragma once
#include "CoreMinimal.h"

struct FMatchScore
{
    int32 Value = 0;
    int32 Read() const { return Value; }
};
```

在设置页的 **Project plugins** 中勾选 `MatchRules`，然后生成、编译并重启。接着在项目的 `Script/` 目录里新建一个 `.as` 文件，就可以直接使用这个结构体，不用写任何绑定代码：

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

从游戏逻辑中调用 `ReadMatchScore()`，得到 `7`。`Copy` 是一份独立的副本，把它改成 `9` 不会影响 `Original`。

## 在脚本里覆盖 C++ 虚函数

想让引擎或其他 C++ 代码调用某个虚函数时，执行你在脚本里写的版本？在配置文件里登记要覆盖的函数，生成并编译后，在脚本类里写一个同名、同签名的方法即可。

### 登记要覆盖的函数

在项目的 `Config/AngelscriptAutoBind/` 下新建 `ScriptVirtualOverrides.ini`。下面的例子让直接继承 `UActorComponent` 的脚本类可以覆盖它的 `OnRegister` 和 `OnUnregister`：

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

`SchemaVersion` 固定写 `1`；`Adapters` 列出下面各节的名字，多个用逗号分隔。每个要覆盖的 C++ 类写一节，节名是 `AngelscriptAutoBind.ScriptVirtualOverrides.` 加上 `Adapters` 里的名字。每节的六个字段都要写，没有内容就留空：

| 字段 | 写什么 |
| --- | --- |
| `NativeClass` | 要覆盖其虚函数的类，写成 `/Script/模块名.类名`，类名不带 `U`、`A` 前缀。 |
| `NativeType` | 这个类的 C++ 类型名，如 `UActorComponent`。 |
| `Interfaces` | 要一并覆盖的 C++ 接口，写成 `/Script/模块名.接口名`，接口名不带 `U` 前缀，多个用逗号分隔；没有就留空。 |
| `Headers` | JSON 数组，列出要包含的头文件：该类、各级 C++ 父类（`UObject` 除外）、接口，以及签名里用到的类型。每项写 `root`（`engine` 或 `project`）、`path`（相对引擎或项目根目录）、`include`（`#include` 的写法）和 `module`（所在模块）。 |
| `Virtuals` | JSON 数组，每项是一个完整签名：`返回类型 声明该函数的类::函数名(参数类型)`，const 函数末尾加 ` const`，不写参数名。声明该函数的类可以是 `NativeClass` 的父类或接口。 |
| `Plugins` | 这些类所在的引擎插件或项目插件名，多个用逗号分隔；类在引擎核心模块里就留空。 |

一节对直接继承 `NativeClass` 的脚本类生效，它们的脚本子类同样生效。同一个 C++ 类可以写多节，但各节的 `Interfaces` 不能相同。

覆盖接口里的虚函数时，在 `Interfaces` 里填接口，把接口的头文件加进 `Headers`，并在 `Virtuals` 里用接口的 C++ 名字，例如 `FName IGameFrameworkInitStateInterface::GetFeatureName() const`。脚本类会自动实现这个接口；同一个 C++ 类有多节、需要指定其中一节时，在父类后面写出接口：`class UMyComp : UPawnComponent, IGameFrameworkInitStateInterface`。

写好后，按上文[生成和编译绑定](#生成和编译绑定)的步骤生成、编译并重启编辑器。生成出的插件放在项目的 `Plugins/` 下，由 AutoBind 维护，不要手改。之后改了配置文件里的任何内容，都要重新生成、编译并重启；只改脚本里的函数体，仍然用普通的热重载。打包游戏时，请把这个配置文件一起留在项目里。

### 写出覆盖方法

让脚本类直接继承这个 C++ 类，写一个与 C++ 函数同名、参数类型一致的方法，建议加上 `override`：

```angelscript
class UPresenceComponent : UActorComponent
{
    void OnRegister() override
    {
        Super::OnRegister();           // 先执行 C++ 原来的实现。
        Print("Registered");
    }

    void OnUnregister() override
    {
        Print("Unregistering");
        Super::OnUnregister();
    }
}
```

- C++ 函数是 const 的，脚本方法也要写 `const`，例如 `FName GetFeatureName() const override`。对象类型的参数写类名，如 `UGameFrameworkComponentManager Manager`。
- `Super::函数名(参数)` 调用上一级的实现：父类是脚本类时是它的覆盖，父类是 C++ 类时是 C++ 原实现。覆盖里不写这句，就不会执行 C++ 原实现。
- 加了 `override`，但签名对不上任何登记过的虚函数时，脚本无法编译。不加 `override` 时，这样的方法只是一个同名的普通方法，C++ 仍然执行自己的实现。

### 调用时执行哪个实现

- C++ 在该脚本类、它的脚本子类或蓝图子类的实例上调用这个虚函数时，执行最派生的那个覆盖。引擎内部和其他 C++ 代码、类指针和接口指针都是如此。没有覆盖的函数仍然执行 C++ 原实现。
- 在脚本里直接调用 `对象.函数名()`，同样执行最派生的覆盖。
- C++ 从其他线程调用时不会进入脚本，执行 C++ 原实现。
- C++ 调用的覆盖在运行中出错（例如空指针访问）时，错误照常写入日志，该次调用改为执行 C++ 原实现。

### 支持的函数

可以覆盖 public 或 protected 的 C++ 虚函数，const 与否都行，同时要满足：

- 参数只能是 UObject 指针（脚本里写类名）、`FName`、`FGameplayTag`，后两者按值传递；
- 返回类型只能是 `void`、`bool`、`FName` 或 `FGameplayTag`；
- 同一节里，同名的虚函数只能登记一个。

不支持引用参数（含 const 引用）、其他类型的参数（如 `bool`、数值、`FString`、枚举）、返回指针或引用、private 虚函数、`final` 类和 `final` 函数、纯虚函数、模板和可变参数函数。

### 出错时看到什么

生成或编译失败时，错误信息以 `script-virtual-` 开头并写明原因，按提示修改即可。最常见的是 `script-virtual-adapter-missing`（脚本类继承了配置里登记的 C++ 类，但生成的插件还没编译好、编辑器还没重启；或者脚本类写出的接口组合在配置里没有对应的一节）、`script-virtual-adapter-stale`（配置改过，但还没重新生成、编译并重启）和 `script-virtual-signature-mismatch`（加了 `override` 的方法签名对不上 `Virtuals` 里的任何一项）。

## 脚本里找不到接口

可以从这几处检查：

- 接口所在的原生插件，以及用到的绑定包，是否已经启用。
- **Enable AutoBind** 是否勾选，接口所在的模块或插件是否也勾选了。
- 生成和编译是否都成功，之后是否重启过编辑器。
- 它是不是只供编辑器使用的接口。这类接口在游戏里用不了。
- **Binding declarations** 里有没有写它被跳过的原因。

少数函数形态不会自动生成绑定，例如 `void*` 参数、函数指针、多层指针（`T**`）、指针加长度的缓冲区，以及要求调用方释放的返回指针。

有些接口已经由[手工绑定](core-manual-bindings.md)提供，可以直接使用。
