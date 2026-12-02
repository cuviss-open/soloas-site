# 项目打包

## 使用编辑器菜单打包

菜单中的三个操作会打开各自对应的 UE 页面：

1. **SoloAS → soloAS Packaging Settings**：打开项目设置页，配置 soloAS 脚本交付、缓存和静态绑定等选项。
2. **SoloAS → UE Packaging Settings**：打开 UE 打包设置页，配置目标平台、地图、Cook 内容及 Pak/IoStore 等选项。
3. **SoloAS → Package Project…**：打开 UE Project Launcher，在其中配置并启动项目打包；可在该窗口查看进度或取消任务。

## 字节码打包

选择字节码打包后，可以交付预编译缓存，省去主体 AS 源码，并减少启动时的预处理和编译。脚本仍在 VM 中执行；如果需要提高运行速度，可选择下文的半 AOT。缓存里的程序数据可以被分析，不能当作加密或防逆向。

在 **项目设置 → 插件 → soloAS 打包** 中选择“字节码”，再用下文的[命令行工具](#用脚本和-ci-打包)依次执行 `clean-cache` 和 `generate-precompiled`，两步使用相同的配置和方案。生成结果保存在 `Saved/SoloASDeveloperTools/Packaging/<生成任务 ID>/Generated/Script/`，其中应有 `Binds.Cache`、`Binds.Cache.Headers` 和 `PrecompiledScript.Cache`；核心扩展默认开启，还需保留工具生成的 `CoreExtensions.packaging.json` 等配套文件。执行 `run` 完成打包后，运行 `python <Tool> --project <Game.uproject> check-package --path <打包目录> --mode bytecode --json`（`<Tool>` 指打包命令行工具，位置见[用脚本和 CI 打包](#用脚本和-ci-打包)）检查交付包，缺失或不匹配时按报错重新生成。

- **怎样进包**：三个核心缓存都存在且非空时，Shipping 构建默认将它们随包交付，不再附带项目 `.as` 源码；启用其他功能时也要保留生成的配套文件。
- **缓存与 exe 不匹配**：没有源码的包会报 `ASR-PRECOMPILED-NO-SOURCE: No compatible precompiled script cache and no script source files are available.`，由维护者重新发布匹配的缓存。`Loaded angelscript precompiled data was for a different build configuration. Discarding all precompiled data.` 表示缓存是用另一套配置生成的。

## 半 AOT 打包（static JIT）

半 AOT 可以提高部分脚本函数的运行速度，代价是编译时间更长、可执行文件更大。

在 **项目设置 → 插件 → soloAS 打包** 中选择“半 AOT”。依次执行 `clean-cache`、`generate-precompiled`，再运行 `python <Tool> --project <Game.uproject> sync-jit --profile <方案名> --json` 同步 JIT C++，三步使用相同配置和方案。接着执行 `run` 构建 Game 并打包；随后运行 `python <Tool> --project <Game.uproject> check-package --path <打包目录> --mode semi_aot --json`，检查 JIT 消费模块是否已链入 exe 且包内缓存匹配。

- **缓存与 exe 的 JIT 不匹配**：会提示 `Loaded angelscript precompiled data does not match the transpiled C++ in the game binary. Transpiled code will not be used!`，改走缓存里的字节码，主要影响性能。模块缓存集合不匹配时可能整组失效。

## 用脚本和 CI 打包

使用随插件提供的 `soloas_package.py` 命令行工具读取或修改配置、管理方案、执行预检和包检查、打包及查询结果。`<Tool>` 是已安装插件里的 `Build/PackagingTool/soloas_package.py`。

执行打包需要在 Windows 上使用原生 Python 和已安装的 Win64 引擎，当前只支持 Win64 目标。`--profile` 指定已保存的方案名；省略时使用项目设置和默认值。下面先查看现有方案，再把 `<方案名>` 换成你保存的方案；若使用项目设置，可去掉 `--profile <方案名>`。

```text
python <Tool> --project <Game.uproject> profiles list --json
python <Tool> --project <Game.uproject> config read --platform Win64 --json
python <Tool> --project <Game.uproject> precheck --profile <方案名> --json
python <Tool> --project <Game.uproject> clean-cache --profile <方案名> --json
python <Tool> --project <Game.uproject> generate-precompiled --profile <方案名> --json
python <Tool> --project <Game.uproject> run --profile <方案名> --json
python <Tool> --project <Game.uproject> status --job <id> --json
```

需要可重复的命名方案时，先创建，再指定方案运行：

```text
python <Tool> --project <Game.uproject> profiles save --name Shipping-bytecode --overrides '{"configuration":"Shipping","deliveryMode":"bytecode"}' --json
python <Tool> --project <Game.uproject> run --profile Shipping-bytecode --json
```

命令中的尖括号内容要替换为实际路径或名字，例如 `D:/MyGame/MyGame.uproject`。`precheck` 报告配置、可选工具链探测和待检查项；`run` 在构建前执行完整检查。

脚本返回可供 CI 读取的结构化进度和结果。配置写入会返回修改差异；每次执行都记录对应的方案和输入版本，便于复查和重复构建。

## 让 AI 帮你准备和执行打包

通过 MCP 执行打包也需要 Windows 原生 Python、已安装的 Win64 引擎，且只支持 Win64 目标。在 **SoloAS → AI 辅助开发** 完成连接后，告诉 AI 你的交付目标，例如“创建 Windows Shipping 字节码方案，检查配置并打包”。AI 可用 `soloas_package_config` 读取配置、`soloas_package_precheck` 预检、`soloas_package_run` 启动打包，并用 `soloas_package_status` 查询进度；它也可以给出修改差异并保存方案，帮助定位失败阶段和查看最终结果。

配置写入、保存方案和取消任务分别使用 `soloas_package_config_write`、`soloas_package_profiles_save` 和 `soloas_package_cancel`。MCP 和命令行使用同一套打包流程，并读取原生设置页写入的项目默认配置。

## 热更 Mod

- **外部 FeatureMod 更新**：独立安装、更新和卸载的功能单元。
- **ModKit 热补丁**：维护者向现有游戏下发函数体修复，默认关闭（`bEnableHotPatch=false`）。

**外部 FeatureMod 更新**

1. 作者用 **SoloAS → FeatureMods → Create FeatureMod** 创建，写 `Script/`，提高版本，按[功能模组](dynamic-modules.md)的要求交付更新包。
2. 打包游戏时，把外部 `FeatureMods/...` 作为 Pak 之外的独立文件部署；外部 Mod 的脚本不编入主体游戏的静态 JIT。
3. 玩家把完整包放到游戏根的 `FeatureMods/<名字>/` 后重启游戏，或用游戏的安装器安装。
4. 同进程更新：验签后请求该 Mod 热重载，编辑器里是 **SoloAS → FeatureMods → Hot reload**。

**ModKit 热补丁**

1. 在 `Config/DefaultEngine.ini` 的 `[/Script/AngelscriptModKit.ModKitSettings]` 里设置 `bEnableHotPatch=true`，并配置可信公钥。
2. 用与目标游戏相同的脚本基线制作补丁，只改函数体，然后预检，必须得到 `MODKIT_PRECHECK_VERDICT verdict=PASS`：

   ```powershell
   & "$UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" $Project -run=ModKitPatchPrecheck "-PatchDir=<补丁目录>" -unattended -nocrashreports -NoMessaging -NullRHI
   ```

3. 签名补丁清单并发布到可信 feed，版本不能低于已接受的版本。
4. 游戏里先执行 `ModKit.Patch.FetchApply <feed>` 拉取、验签并落盘，看到 `MODKIT_PATCH_STAGED` 后再执行 `ModKit.Patch.Apply <PatchId>`。成功输出 `MODKIT_PATCH_APPLIED`。

- **能热更什么**：函数体。属性、类型布局或函数签名的变化会被拒绝，输出 `reason=structural-required`，旧代码保留。
- **只在本次会话有效**：热补丁重启后不会自动重放，修复要并入后续正式版本。
- **部分应用**：出现 `MODKIT_PATCH_APPLIED_PARTIAL` 表示已经部分换入，应停止分发该补丁，重启回到基线，再发布只改函数体的修复。
