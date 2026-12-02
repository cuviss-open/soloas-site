# SoloAS 菜单

编辑器的 **SoloAS** 菜单提供常用开发工具：

- **项目打包**：打开 soloAS 打包设置、UE 打包设置或 UE Project Launcher，详见[项目打包](packaging.md)。
- **AI 辅助开发**：复制 MCP 配置，连接支持 MCP 的 AI 工具，详见 [AI 辅助开发](ai-assisted.md)。
- **[C++ Toolchain](requirements.md#c-工具链)**（仅 Windows）：查看和选择工具链、安装或卸载托管工具链。
- **在 VS Code 中打开**：生成并打开脚本工作区，需启用 SoloAS Developer Tools，详见[代码编辑器](requirements.md#代码编辑器)。
- **FeatureMods**：打开功能模组管理窗口，详见[功能模组](dynamic-modules.md#使用方式)。
- **AutoBind**：打开自动绑定设置，刷新和编译项目绑定，详见[自动绑定](auto-binding.md)。

## Resave assets with empty engine version（重新保存引擎版本为空的资产）

加载资产时出现 `Asset has been saved with empty engine version` 警告，可使用此项处理；从 UE-AS fork 迁移的项目较常遇到此问题。此操作会重新保存项目内已保存引擎版本为空的资产。完成后，编辑器会报告成功、失败和跳过的数量。

## Fix assets affected by load-time rebinding（修复加载时重新绑定影响的资产）

编辑器提示 `SoloAS deferred a script reload while assets were loading. Reload the affected assets.` 时，可使用此项。此操作会从磁盘重新加载受影响的项目资产；未保存的资产和项目之外的资产会跳过。完成后，编辑器会报告成功、失败和跳过的数量。

## About soloAS（关于 soloAS）

此项列出已安装的 soloAS 插件版本。也会显示当前 UE 版本是否受支持。

## Check for updates（检查更新）

只有点击此项时，编辑器才会联网检查更新。发现新版本时，可选择 **Update (restart editor to finish)**（更新，重启编辑器后完成）；步骤和限制见[更新 soloAS](requirements.md#更新-soloas)。
