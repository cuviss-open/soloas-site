# 功能一览

## Angelscript（插件核心）

### 脚本语言与类型

| 功能 | 说明 |
| --- | --- |
| 脚本类、Actor 与组件、脚本结构体 | 用 AngelScript 定义脚本类型，并使用 Unreal 反射属性与结构体。（UE-AS fork 原有） |
| 条件编译预处理器 | 使用 `#if` 等指令按构建条件编译脚本代码。（UE-AS fork 原有） |
| 函数库与 mixin | 在脚本中使用扩展 Unreal 类型的函数库与 mixin。（UE-AS fork 原有） |

### 蓝图互操作

| 功能 | 说明 |
| --- | --- |
| 蓝图互操作 | 让脚本类与蓝图协作，供蓝图继承脚本类、调用脚本函数并响应脚本事件。（UE-AS fork 原有） |

### 编辑、调试与编辑器集成

| 功能 | 说明 |
| --- | --- |
| 编辑器热重载 | 保存脚本后在编辑器中热重载，PIE 中立即生效。（UE-AS fork 原有） |
| VS Code 编辑与调试 | 配合 soloAS 的 VS Code 扩展（也可用 Hazelight 原版 Unreal Angelscript 扩展）提供补全、诊断、代码导航、断点和变量检查。（UE-AS fork 原有） |
| UMG 集成 | 在 UMG 中使用脚本支持。（UE-AS fork 原有） |
| StateTree 集成 | 在 StateTree 中使用脚本节点。 |
| AI Graph 集成 | 在 AI Graph 中使用脚本节点。 |

### 脚本测试与覆盖率

| 功能 | 说明 |
| --- | --- |
| 代码覆盖率 | 统计脚本执行过的代码行并生成覆盖率报告。（UE-AS fork 原有） |
| 脚本单元测试 | 在项目中编写并运行 AngelScript 单元测试。（UE-AS fork 原有） |

### 对象生命周期与脚本缓存

| 功能 | 说明 |
| --- | --- |
| [对象生命周期保障](core.md#主要区别与改进) | 修复垃圾回收或热重载时同一个脚本对象的析构函数可能执行两次的问题。 |
| [预编译缓存诊断](core.md#主要区别与改进) | 发现预编译脚本缓存损坏或截断时会明确拒绝并报告错误。 |

### Unreal Engine 与编辑器支持

| 功能 | 说明 |
| --- | --- |
| [原版 UE 插件集成](core.md#主要区别与改进) | 以项目插件在未经修改的 Unreal Engine 上使用 AngelScript，无需自行编译引擎。 |

## 核心扩展

| 功能 | 说明 |
| --- | --- |
| [UE 接口](extensions.md#ue-接口) | 在脚本中定义和使用 UE 接口。 |
| [蓝图继承](extensions.md#蓝图继承) | 让脚本类继承蓝图类，并调用蓝图函数和变量。 |
| [蓝图结构体](extensions.md#蓝图结构体) | 在脚本中使用配置映射的蓝图结构体。 |
| [原生事件的父类实现](extensions.md#原生事件的父类实现) | 从脚本调用原生事件的父类实现。 |
| [委托和容器算法的 lambda](extensions.md#委托和容器算法的-lambda) | 为委托和容器算法使用捕获变量的 lambda。 |
| [删除脚本类的回收](extensions.md#删除脚本类的回收) | 重载后回收已删除且没有存活实例的脚本类。 |
| [按需关闭功能](extensions.md#按需关闭功能) | 在配置中关闭不需要的扩展功能。 |

## 功能模组（Feature Mod）

| 功能 | 说明 |
| --- | --- |
| [使用方式](dynamic-modules.md#使用方式) | 在编辑器中创建、检查和使用功能模组。 |
| [Mod 配置：FeatureMod.json](dynamic-modules.md#mod-配置featuremodjson) | 在清单中配置模组版本、依赖和蓝图映射。 |
| [官方 Mod 的签名与玩家 Mod 的权限](dynamic-modules.md#官方-mod-的签名与玩家-mod-的权限) | 了解不同模组的来源、权限和信任设置。 |

## 手工绑定核心

| 功能 | 说明 |
| --- | --- |
| [FAny：保存并读取不同类型的值](core-manual-bindings.md#fany保存并读取不同类型的值) | 保存和读取不同类型的值。 |
| [指针：三大智能指针+裸指针](core-manual-bindings.md#指针三大智能指针裸指针) | 在脚本中使用智能指针和裸指针。 |
| [异步与多线程：自由书写异步任务、简单调度多线程并行](core-manual-bindings.md#异步与多线程自由书写异步任务简单调度多线程并行) | 在后台执行任务或并行计算。 |
| [异步：TTask](core-manual-bindings.md#异步ttask) | 用 TTask 发起后台任务。 |
| [多线程：ParallelFor](core-manual-bindings.md#多线程parallelfor) | 用 ParallelFor 并行执行独立计算。 |
| [原生委托](core-manual-bindings.md#原生委托) | 绑定 UE 原生委托并注册回调。 |
| [常用 UE 手工绑定](core-manual-bindings.md#常用-ue-手工绑定) | 使用常见的对象、动画、导航、UI 和资产接口。 |
| [数据表行类型](core-manual-bindings.md#数据表行类型) | 为空数据表指定行类型。 |
| [Gameplay Tag 事件句柄](core-manual-bindings.md#gameplay-tag-事件句柄) | 注册和取消 Gameplay Tag 事件订阅。 |

## 自动绑定

| 功能 | 说明 |
| --- | --- |
| [勾选要绑定的内容](auto-binding.md#勾选要绑定的内容) | 勾选要生成接口的引擎模块和插件。 |
| [生成和编译绑定](auto-binding.md#生成和编译绑定) | 生成并编译后，在脚本里调用新接口。 |
| [在脚本里覆盖 C++ 虚函数](auto-binding.md#在脚本里覆盖-c-虚函数) | 登记 C++ 虚函数后，在脚本类里覆盖它们，引擎调用时执行脚本里的实现。 |
| [脚本里找不到接口](auto-binding.md#脚本里找不到接口) | 排查脚本里找不到接口的原因。 |

## 手工绑定包

| 功能 | 说明 |
| --- | --- |
| [GAS：用脚本写技能和属性](manual-binding-packs.md#gas用脚本写技能和属性) | 用脚本编写技能和属性。 |
| [Enhanced Input：在脚本里响应输入](manual-binding-packs.md#enhanced-input在脚本里响应输入) | 在脚本中响应输入。 |
| [SoloASPacks：补充你正在用的功能](manual-binding-packs.md#soloaspacks补充你正在用的功能) | 按需启用其他功能的绑定包。 |

## 项目打包

| 功能 | 说明 |
| --- | --- |
| [使用编辑器菜单打包](packaging.md#使用编辑器菜单打包) | 从编辑器菜单打开打包设置和工具。 |
| [字节码打包](packaging.md#字节码打包) | 生成预编译脚本缓存并随游戏交付。 |
| [半 AOT 打包（static JIT）](packaging.md#半-aot-打包static-jit) | 将可生成的脚本函数编译进游戏。 |
| [用脚本和 CI 打包](packaging.md#用脚本和-ci-打包) | 从命令行或 CI 准备和执行打包。 |
| [让 AI 帮你准备和执行打包](packaging.md#让-ai-帮你准备和执行打包) | 让 AI 帮忙配置和执行打包。 |
| [热更 Mod](packaging.md#热更-mod) | 为已发布的游戏打包 Mod 修复。 |

## SoloAS 菜单

| 功能 | 说明 |
| --- | --- |
| [Resave assets with empty engine version（重新保存引擎版本为空的资产）](soloas-menu.md#resave-assets-with-empty-engine-version重新保存引擎版本为空的资产) | 重新保存引擎版本为空的资产。 |
| [Fix assets affected by load-time rebinding（修复加载时重新绑定影响的资产）](soloas-menu.md#fix-assets-affected-by-load-time-rebinding修复加载时重新绑定影响的资产) | 修复加载时重新绑定影响的资产。 |
| [About soloAS（关于 soloAS）](soloas-menu.md#about-soloas关于-soloas) | 查看 soloAS 信息。 |
| [Check for updates（检查更新）](soloas-menu.md#check-for-updates检查更新) | 检查 soloAS 更新。 |

## AI 辅助开发

| 功能 | 说明 |
| --- | --- |
| [人用 VS Code 查看和编写](ai-assisted.md#人用-vs-code-查看和编写) | 在 VS Code 中查看和编写脚本。 |
| [AI 用 MCP 辅助开发](ai-assisted.md#ai-用-mcp-辅助开发) | 让 AI 通过 MCP 查询项目并辅助开发。 |
| [复制给 AI，让它帮你配置](ai-assisted.md#复制给-ai让它帮你配置) | 复制一段话给 AI 编程工具，让它帮你完成本地工程配置。 |
| [MCP 能提供什么](ai-assisted.md#mcp-能提供什么) | 查询 API 和工程信息，检查诊断，批量编辑脚本，并使用打包和调试工具。 |

## 环境配置与快速上手

| 功能 | 说明 |
| --- | --- |
| [C++ 工具链](requirements.md#c-工具链) | 安装和选择 C++ 工具链。 |
| [代码编辑器](requirements.md#代码编辑器) | 配置 VS Code 编辑脚本。 |
