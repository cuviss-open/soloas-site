# 环境配置与快速上手

## 环境配置

### 引擎版本

<!-- generated-engine-support:start -->
soloAS 0.5.0 的所有插件支持原版 UE 5.8.4、5.9.0。
<!-- generated-engine-support:end -->

其中 UE 5.9.0 为 Beta 支持；核心四插件（`AngelscriptRuntime`、`SoloASBridge`、`AngelscriptGAS`、`AngelscriptEnhancedInput`）覆盖 UE 5.4–5.9。

请按当前 Unreal Engine 版本选择完整插件包：

- **UE 5.8.4 与 UE 5.9.0（Beta）**：[soloAS v0.5.0](https://github.com/cuviss-open/soloAS/releases/tag/v0.5.0)
- **UE 5.7.4（完整预编译/源码包）**：[soloAS v0.4.2](https://github.com/cuviss-open/soloAS/releases/tag/v0.4.2)（详见[更新日志 0.4.2](changelog.md)）
- **UE 5.4–5.6（完整包）**：[soloAS v0.1.3](https://github.com/cuviss-open/soloAS/releases/tag/v0.1.3)（详见[更新日志 0.1.3](changelog.md)）

各版本的行为差异见[不同 UE 版本的适配差异](ue-version-differences.md)。

### 操作系统

- Windows 11 x64 是主要支持与验收平台；Windows 10 未列入正式支持平台。

### C++ 工具链

C++ 工程和 Windows 源码包需要 C++ 工具链。推荐按 UE 官方文档[为虚幻引擎 C++ 项目设置 Visual Studio](https://dev.epicgames.com/documentation/zh-cn/unreal-engine/setting-up-visual-studio-development-environment-for-cplusplus-projects-in-unreal-engine) 安装 Visual Studio 及其要求的组件。

- Win64 发布包按各 UE 版本可用的最低 MSVC 版本构建，兼容 UE 支持的所有 MSVC 版本；按 UE 官方要求安装工具链即可。纯蓝图工程使用预编译包时可直接在编辑器内使用；Windows 源码包需要 C++ 工程并在安装后编译项目。

暂时无法安装 Visual Studio 时，可以使用 soloAS 0.2.0 起提供的 Windows 托管工具链作为备用，供编辑器发起的编译和打包使用，需启用 **SoloAS Developer Tools** 插件：

- 在 **SoloAS → C++ Toolchain** 菜单安装或卸载托管工具链。工具从微软官方下载，需同意 Microsoft Build Tools 和 Windows SDK 许可；安装在当前用户目录，不影响已有 Visual Studio。
- 在 **项目设置 → SoloAS → C++ Toolchain** 中，默认的 **Auto** 优先使用已安装的 Visual Studio，不可用时才使用托管工具链；**Managed toolchain** 和 **My own toolchain** 分别指定对应工具链。更改后重启编辑器。[项目打包](packaging.md)的打包前检查会报告工具链状态。

### 代码编辑器

- 推荐在 VS Code 安装 **soloAS** 扩展：[VS Code 市场](https://marketplace.visualstudio.com/items?itemName=cuviss.soloas) 或 [Open VSX](https://open-vsx.org/extension/cuviss/soloas)。扩展和 soloAS 插件都使用最新版本，才能完整使用蓝图父类和接口补全、lambda 回调断点（版本信息见[更新日志](changelog.md)）。
- 也可以使用 Hazelight 原版 Unreal Angelscript 扩展，详见 [Hazelight 文档站](https://angelscript.hazelight.se)。
- 启用 **SoloAS Developer Tools** 后，在编辑器选择 **SoloAS → 在 VS Code 中打开**。这会生成并打开包含项目、插件和 Mod 脚本的多根工作区，供补全、诊断、跳转和调试使用。工作区只包含引擎实际加载的脚本目录。只打开一个 `Script/` 文件夹时，扩展会在状态栏提示改用生成的工作区。目录顺序和 Mod 依赖规则见[功能模组](dynamic-modules.md)。
- 正常启动编辑器，不要加 `-NoMessaging` 或 `-NoASDebugServer`，它们会关掉扩展用到的 DebugServer。

## 快速上手

1. **新建项目**：用原版 UE 新建一个项目。
2. **复制插件**：按你的 UE 版本下载对应发布包（UE 5.8.4 与 5.9.0 Beta 下载 [v0.5.0](https://github.com/cuviss-open/soloAS/releases/tag/v0.5.0)，UE 5.7.4 下载 [v0.4.2](https://github.com/cuviss-open/soloAS/releases/tag/v0.4.2)，UE 5.4–5.6 下载 [v0.1.3](https://github.com/cuviss-open/soloAS/releases/tag/v0.1.3)）。预编译包和源码包都解压到项目的 `Plugins/` 下，得到 `Plugins/soloAS/`。调试符号包仅在调试或查看崩溃堆栈时需要，解压到同一位置覆盖文件。Win11 可以直接解压，Win10 需要先安装 7-Zip。使用发布页的 `SHA256SUMS` 校验下载文件。
3. **生成并构建**（Windows 使用源码包时）：关闭编辑器，在 `.uproject` 上右键选择 **Generate Visual Studio project files**，打开 `.sln`，构建 `<项目名>Editor`、Win64、Development，再打开 `.uproject`。
4. **启用插件**：在编辑器的插件窗口勾选除手工绑定包外的全部 soloAS 插件，并按提示重启编辑器。手工绑定包按需启用，且需同时启用对应的原生插件，详见[绑定包](manual-binding-packs.md)。如果不需要编辑器内的工具链管理、soloAS 项目打包、AI 辅助开发工具和 VS Code 多根工作区，可关闭 SoloAS Developer Tools。
5. **写代码**：之后就可以在 `<Project>/Script/` 里写 AngelScript（`.as`）代码；`<Project>` 表示你的项目目录，例如 `MyProject/Script/`。修改脚本不需要重启编辑器。第一个脚本见下。

保存一个继承 `AActor` 的脚本类，在 `BeginPlay` 里打印文字。把它放进关卡或由游戏逻辑生成后，游戏视口会显示 “Hello from soloAS!” 数秒，Output Log 也会记录这段文字：

```angelscript
class AFirstScriptActor : AActor
{
    bool bHelloWorldShown = false;

    UFUNCTION(BlueprintOverride)
    void BeginPlay()
    {
        Print("Hello from soloAS!");
        bHelloWorldShown = true;
    }
}
```

## 更新 soloAS

**方式一：通过 soloAS 菜单更新（Windows 正式发布包）**

Windows 的正式预编译包和源码包支持菜单更新，安装目录需完整并保留发布清单（其中包含校验和地址）。打开项目后，在 [**SoloAS** 菜单](soloas-menu.md)选择 **Check for updates（检查更新）**。发现新版本时，点击 **Update (restart editor to finish)（更新，重启后完成）**。下载和校验完成后，按提示重启；更新程序会替换文件并重新打开项目。

更新会保留你在插件目录中修改或新增的配置，遇到冲突会列出供你处理；更新失败会自动恢复旧版本。安装在引擎目录时，更新可能请求管理员授权。拒绝授权时，请改用方式二。

仓库源码检出、目录不完整或缺少发布清单的安装，请使用方式二手动更新。

**方式二：整体替换（适用于所有版本）**

1. 关闭编辑器，并查看[更新日志](changelog.md)以及[不同 UE 版本的适配差异](ue-version-differences.md)中与你使用的 UE 版本对应的内容。
2. 确认插件实际安装根是项目的 `Plugins/soloAS/` 或目标引擎的 `<UE>/Engine/Plugins/soloAS/`，并备份该目录中自行修改或新增的文件。替换同一个安装位置：删除原有的整个 `soloAS/` 目录，再按你的 UE 版本下载对应发布包（UE 5.8.4 与 5.9.0 Beta 下载 [v0.5.0](https://github.com/cuviss-open/soloAS/releases/tag/v0.5.0)，UE 5.7.4 下载 [v0.4.2](https://github.com/cuviss-open/soloAS/releases/tag/v0.4.2)，UE 5.4–5.6 下载 [v0.1.3](https://github.com/cuviss-open/soloAS/releases/tag/v0.1.3)）并解压到相同的 `Plugins/` 目录；不要直接覆盖旧文件，以免新版已删除的文件残留。如果各插件直接放在 `Plugins/` 文件夹下，请先移除旧版 soloAS 插件目录，再解压新包。根据新版本默认值合并备份中的自定义配置。若编辑器日志提示重复安装，请按下方“插件目录与依赖”中的说明移除多余副本。
3. 使用源码包时，重新编译 C++ 工程。
4. 打开编辑器，等待脚本自动重新编译，并查看输出日志。

项目自己的配置保存在项目的 `Config/` 目录中，不受插件更新影响。

## 插件目录与依赖

也可以安装到 `<UE>/Engine/Plugins/` 供该引擎的多个项目使用；项目级安装更便于固定版本。不要在引擎和项目中同时安装同名插件，也不要在项目里留两份。

`StateTree` 是可选依赖，只在项目用到相关功能时启用。

使用源码包，或更改了插件的 C++ 之后，关闭编辑器，重新生成项目文件并重建 Editor target，再启动编辑器。命令中的 `<UE>`、`<ProjectName>` 和 `<Project>` 分别替换为引擎目录、项目名和项目目录，例如 `C:/UnrealEngine`、`MyGame`、`D:/MyGame`。命令行的等价构建：

```bat
"<UE>\Engine\Build\BatchFiles\Build.bat" <ProjectName>Editor Win64 Development -Project="<Project>\<ProjectName>.uproject" -NoUBA -NoMessaging
```

常见提示：

- 重复安装：`The same version (v1) of plugin 'Angelscript' exists at '<第一处路径>' and '<第二处路径>' - second location will be ignored.`，删掉多余的一份。
- 缺少依赖：检查发布包是否完整，并按原有目录结构解压插件。
- 模块缺失：`Plugin 'Angelscript' failed to load because module 'AngelscriptCode' could not be found.  Please ensure the plugin is properly installed, otherwise consider disabling the plugin for this project.`，重新生成项目文件并构建 Editor。
- 版本不符：`Plugin 'Angelscript' failed to load because module 'AngelscriptCode' does not appear to be compatible with the current version of the engine.  The plugin may need to be recompiled.`，用当前引擎重新编译。

## 绑定组件与工具

使用同一发布版本配套的插件。手工绑定核心提供常用接口；[AutoBind](auto-binding.md)按项目选择生成更多绑定；[绑定包](manual-binding-packs.md)按需提供特定系统的接口。AutoBind 与绑定包供原版 Unreal Engine + soloAS 使用，UE-AS fork 不安装它们。
