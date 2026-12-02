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

1. 选择 **SoloAS → AutoBind → Refresh project bindings**，按当前勾选生成接口。第一次生成可能要等一段时间，快慢取决于电脑配置。
2. 选择 **SoloAS → AutoBind → Compile project bindings**。编译完成后重启编辑器。
3. 在脚本里用代码补全查看新接口的名字和参数。

找不到想要的接口时，打开设置页的 **Binding declarations**，可以看到采集状态，以及接口被跳过的原因。

以下几点需要留意：

- 改了勾选，或者启用、停用了原生插件或绑定包，要重新生成、编译并重启。
- 只供编辑器使用的接口不能在游戏里调用。发布前请单独构建一次 Game 目标。
- 静态编译完成前，可以在 Windows 编辑器里先靠动态绑定试写脚本；游戏运行和打包必须用静态编译的结果。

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

## 脚本里找不到接口

可以从这几处检查：

- 接口所在的原生插件，以及用到的绑定包，是否已经启用。
- **Enable AutoBind** 是否勾选，接口所在的模块或插件是否也勾选了。
- 生成和编译是否都成功，之后是否重启过编辑器。
- 它是不是只供编辑器使用的接口。这类接口在游戏里用不了。
- **Binding declarations** 里有没有写它被跳过的原因。

有些接口已经由[手工绑定](core-manual-bindings.md)提供，可以直接使用。
