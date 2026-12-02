# AI 辅助开发

## 人用 VS Code 查看和编写

- 安装：在 VS Code 扩展面板搜索 “soloAS”，也可以从 [VS Code 市场](https://marketplace.visualstudio.com/items?itemName=cuviss.soloas) 或 [Open VSX](https://open-vsx.org/extension/cuviss/soloas) 安装。
- 打开工程：启用 **SoloAS Developer Tools**，在编辑器选择 **SoloAS → 在 VS Code 中打开**。
- 扩展提供补全、签名提示、F12 跳转、诊断和调试，保存后的编译错误回到 Problems 面板；**Angelscript API** 侧栏可搜索、列出和查看 API 详情。soloAS 扩展完整覆盖 Hazelight 原版扩展的功能。如果也安装了原版扩展，soloAS 会一次性提示你停用它；两个扩展同时启用会出现重复诊断。
- 调试：编辑器运行时，VS Code 会连接调试服务，可以设置断点、单步执行、查看变量，lambda 回调里的断点也能用。
- 扩展通过编辑器的 AS DebugServer 取得类型和编译信息，默认端口 `27099`，自动连接。改过端口时，让 `SoloAS.unrealConnectionPort` 与工程 Angelscript 设置里的 Connection Port 一致。
- 编辑器没运行，或用 `-NoMessaging`、`-NoASDebugServer` 启动时，实时功能不可用。

## AI 用 MCP 辅助开发

**SoloASMcpHost** 随 SoloASDeveloperTools 提供，位于 `Binaries/ThirdParty/SoloASMcpHost/Win64/`，已经编译好，直接运行，不需要安装 .NET，也不需要自己构建。AI 工具通过 stdio 启动 Host，它再连接本机编辑器的 `127.0.0.1:27099`。

在编辑器里点 **SoloAS → AI 辅助开发 → 复制 MCP 配置**，会生成已经填好 Host、引擎目录、`.uproject` 路径和端口的配置，粘贴进 AI 工具即可。

Claude Code 用下面的命令添加，其他 AI 工具把同样的命令和参数配成本地 stdio 的 MCP，或合并进工程根的 `.mcp.json`（尖括号里的值菜单已经填好）：

```text
claude mcp add --transport stdio --scope project soloas-angelscript -- "<SoloASDeveloperTools>/Binaries/ThirdParty/SoloASMcpHost/Win64/SoloASMcpHost.exe" --engine "<UERoot>" --project "<Project.uproject>" --lane stock --debug-host 127.0.0.1 --debug-port 27099
```

```json
{
  "mcpServers": {
    "soloas-angelscript": {
      "type": "stdio",
      "command": "<SoloASDeveloperTools>/Binaries/ThirdParty/SoloASMcpHost/Win64/SoloASMcpHost.exe",
      "args": [
        "--engine", "<UERoot>",
        "--project", "<Project.uproject>",
        "--lane", "stock",
        "--debug-host", "127.0.0.1",
        "--debug-port", "27099"
      ]
    }
  }
}
```

- **在线与离线**：可用的 API 以运行中编辑器的类型表为准，包含已注册的原生绑定和已编译的脚本类型。首次查询 API 前先启动编辑器并连接一次；之后即使编辑器关闭，也可查询上次保存的类型信息。若返回 `DebugServer runtime type table is not available yet`，表示没有可用快照，请重新连接编辑器后查询。
- **和 UE 官方 MCP 并用**：soloAS 的 Host 负责 AS 的 API、脚本类型、诊断和调试；UE 的 `ModelContextProtocol` 负责编辑器里的资产、场景等操作，端口和协议都与 `27099` 无关，两者互不依赖。

## 复制给 AI，让它帮你配置

在能访问本地 UE 工程、运行命令并修改文件的 AI 编程工具里，复制下面这段话，再告诉它你想实现的功能：

> 请参考当前工程安装的 soloAS 插件文档和官网“AI 辅助开发”页，帮我配置本地工程。先找到 UE、`.uproject`、Developer Tools 和 AutoBind，把 SoloASMcpHost 接入当前 AI 工具的 MCP 客户端，并确认它连接的是这个工程的编辑器。
>
> 根据我要实现的功能，查询实际可用的 API，配置 AutoBind 选择、`FeatureMod.json` 依赖，以及 `ModKitSettings` 中需要的玩家外部 Mod 禁止规则。优先使用 SoloAS 菜单；没有对应表单时再修改项目配置，并保留原有内容。需要时刷新绑定，告诉我接下来要做的原生编译和重启步骤。
>
> 请区分离线快照和编辑器实时结果，并核实 Mod 是否获准调用所选 API。缺少路径或功能需求时，只问完成配置所需的问题。最后给我配置差异和实际验证结果。

AI 写入的配置位置：
- AutoBind 的选择：`Config/DefaultAngelscriptAutoBind.ini`
- Mod 自己的配置：`<Mod 根目录>/FeatureMod.json`
- 玩家外部模组 API 限制：`Config/DefaultEngine.ini` 里的 `[/Script/AngelscriptModKit.ModKitSettings]`

生成新的原生绑定后，需要原生编译并重启编辑器。

## MCP 能提供什么

- **API 查询，只读**：让 AI 搜索当前工程可用的类型、函数和属性，查看签名、来源与符号元数据，也可按模块或类型浏览、比较 API 目录的变化。默认先搜索核心 API；找不到时可扩大到全部 API。这些查询不会修改工程。
- **脚本类型和工程信息，只读**：列出编辑器当前已编译的脚本类型，读取工程、插件、脚本根和连接状态，读取编辑器推送的编译诊断。
- **批量编辑脚本**：AI 可以先调用 `as_edit_begin` 暂停自动编译，保存所有文件后再调用 `as_edit_end`，并检查这次编译的结果。暂停默认持续 120 秒，最多可设为 600 秒；超时或连接断开后会自动恢复并编译，期间你手动保存的脚本也会一起编译。需要提前恢复时，使用 **SoloAS → AI 辅助开发** 菜单；需要主动编译时，调用 `as_compile`。
- **项目打包工具**：通过 Developer Tools 查询配置、预检并运行打包，也可按工具权限保存打包设置或请求取消任务。
- **调试**：读取暂停时的调用栈和变量；设置和清除断点、继续和单步执行、求值表达式，这些会改变断点或执行状态，求值还可能有副作用，不是只读。

API 查得到不等于某个 Mod 获准调用；玩家外部模组可调用的 API 受项目的 API 限制规则约束。
