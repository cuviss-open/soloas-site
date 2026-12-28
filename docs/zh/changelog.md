# 更新日志

按 Unreal Engine 版本直达发布包：UE 5.8.4 与 UE 5.9.0（Beta）→ [v0.5.0](https://github.com/cuviss-open/soloAS/releases/tag/v0.5.0)；UE 5.7.4（完整预编译/源码包）→ [v0.4.2](https://github.com/cuviss-open/soloAS/releases/tag/v0.4.2)；UE 5.4–5.6（完整包）→ [v0.1.3](https://github.com/cuviss-open/soloAS/releases/tag/v0.1.3)。详见[环境配置](requirements.md)。

## 0.5.0 · UE 5.8.4–5.9.0

### 版本支持

- 全部插件支持原版 UE 5.8.4 与 UE 5.9.0（Beta 支持），并提供两个版本的 Win64 预编译包与调试符号包。
- 核心四插件（`AngelscriptRuntime`、`SoloASBridge`、`AngelscriptGAS`、`AngelscriptEnhancedInput`）覆盖 UE 5.4–5.9。如需在旧版 UE 上使用完整插件包，请参考 0.4.x（UE 5.7.4–5.8.4）或 0.1.x（UE 5.4.4–5.8.4）。
- 更多 soloAS 信息请访问：[soloAS 首页](https://soloas.cuviss.com/zh/)、[使用文档](https://soloas.cuviss.com/docs/zh/overview.html)。

### 新增功能

- 新增对原版 Unreal Engine 5.9.0 的全插件 Beta 支持，涵盖编辑器工作流、打包游戏、AutoBind 与功能模组。
- 新增 `UFUNCTION` 绑定的 `TOptional` 参数支持。
- 新增 `FFloatInterval`、`FInt32Interval` 与 `GetAttachParentActorOfClass` 脚本绑定。
- 新增编辑器菜单共享 section 支持，以及用于校验预编译脚本数据的 `-as-verify-precompilation` 命令行选项。

### 变化

- 同步上游 Unreal Engine AngelScript 改进：优化预编译反射数据的内存占用，并在 Shipping 构建中剔除 `FScopeCycleCounter` 以降低开销。
- 弃用 `FName` 与 `FString` 之间的直接比较，并收紧 RPC 签名与 `DefaultComponent` 声明的编译期校验。
- VS Code 扩展 **soloAS** 0.5.0 同步发布，支持在 `access` 说明符中使用带点号的模块路径与命名空间标识符，并修复构造函数文档注释与签名提示定位。

### 其他说明

- AutoBind 和绑定包用于原版 Unreal Engine + soloAS，不用于 UE-AS fork。

## 0.4.2 · UE 5.7.4–5.8.4

### 版本支持

- 当前版本支持 UE 5.7.4 和 5.8.4。
- 历史版本支持在 0.1.x（UE 5.4.4–5.8.4）；本次更新不包含对其的修复。
- 更多 soloAS 信息请访问：[soloAS 首页](https://soloas.cuviss.com/zh/)、[使用文档](https://soloas.cuviss.com/docs/zh/overview.html)。

### 修复

- 没有活跃 lambda 槽位时，垃圾回收不再执行全量 UObject 扫描。
- 修复动态委托回调包含 `const` 引用参数（如 `const TArray&`）时绑定失败的问题。
- 修复将同一个只读引用变量同时传入原生函数的多个 `const` 引用参数（如 `const FGameplayTagRequirements&`）时调用失败的问题。
- 仅修改脚本枚举的注释或提示文本时，现在会执行软重载并原地更新 `UEnum` 提示，不再触发全量重载。
- 修复 AutoBind 遇到项目已手工绑定的 `const` 对象句柄时产生重复签名编译错误的问题。
- 修复目标版本缺少当前引擎预编译包时，编辑器内更新器的处理异常。

### 变化

- 编辑器内更新器现支持在 Win64 预编译包与源码包之间双向切换。
- AutoBind 扩展了可生成绑定的 C++ 声明范围（普通 C++ 方法的只读值类型引用参数、`const TWeakObjectPtr<T>&` 与 `const TSubclassOf<T>&` 参数、标量 typedef 别名，以及已注册的作用域枚举），并在生成阶段复用依赖预检以缩短刷新耗时。
- 蓝图热重载被拒绝时，核心扩展现会在编辑器诊断中输出更清晰的逐项原因与重载摘要。

### 其他说明

- AutoBind 和绑定包用于原版 Unreal Engine + soloAS，不用于 UE-AS fork。

## 0.4.1 · UE 5.7.4–5.8.4

### 版本支持

- 当前版本支持 UE 5.7.4 和 5.8.4。
- 历史版本支持在 0.1.x（UE 5.4.4–5.8.4）；本次更新不包含对其的修复。
- 更多 soloAS 信息请访问：[soloAS 首页](https://soloas.cuviss.com/zh/)、[使用文档](https://soloas.cuviss.com/docs/zh/overview.html)。

### 新增功能

- 可在脚本中重写已配置的 C++ 虚函数。
- 在项目设置中取消勾选 **Start AngelScript Debug Server**，重启编辑器即可关闭调试服务器。

### 修复

- 修复修改 BindWidget 类型或枚举说明后，嵌套控件全量重载可能导致的崩溃。
- 修复 VS Code 无法列出已有蓝图子类的问题。
- 用 `NewObject` 或 `SpawnActor` 创建脚本类的蓝图子类实例时，保留指定模板的属性值。
- 修复垃圾回收后移除脚本类时可能发生的崩溃。
- 修正 MCP 配置中的引擎路径，避免编辑器后台节流中断已认证的 MCP 连接。

### 变化

- 针对 0.4.0 的两项已知问题，AutoBind 现可为更多使用引用、指针参数或返回引用、指针、智能指针的函数生成绑定。同一项目再次刷新时会复用结果，缩短生成时间。

### 其他说明

- AutoBind 和绑定包用于原版 Unreal Engine + soloAS，不用于 UE-AS fork。
- 我们通过强制推送清理了历史提交中的多余署名。部分提交 SHA 和标签指向已变更，代码内容不变。

## 0.4.0 · UE 5.7.4–5.8.4

### 版本支持

- 当前版本支持 UE 5.7.4 和 5.8.4。
- 历史版本支持在 0.1.x（UE 5.4.4–5.8.4）；本次更新不包含对其的修复。
- 更多 soloAS 信息请访问：[soloAS 首页](https://soloas.cuviss.com/zh/)、[使用文档](https://soloas.cuviss.com/docs/zh/overview.html)。

### 新增功能

- 手工绑定核心：脚本可直接使用动态类型、智能指针、异步任务和多线程并行计算。
- AutoBind：在项目设置里勾选要用的引擎模块、引擎插件和项目自己的 C++ 插件，自动生成脚本可直接调用的接口。
- SoloASPacks 为 PCG、Niagara、Game Features、Common UI、Gameplay Abilities、Enhanced Input、Gameplay Graph、Modular Gameplay 和 Property Binding Utils 提供可选绑定。
- 没有 USTRUCT 的普通 C++ 结构体也能作为脚本类的属性，并支持蓝图拆分和组装、细节面板编辑和随资产保存。

### 其他说明

- AutoBind 和绑定包用于原版 Unreal Engine + soloAS，不用于 UE-AS fork。
- 暂不提供 Mac 支持。
- 已知待优化：部分带引用参数、指针参数，或返回引用、指针、智能指针的 C++ 接口，AutoBind 还不会生成绑定；跳过原因可在 AutoBind 设置页的 Binding declarations 里查看。
- 后续将增加更多 C++ API 的绑定覆盖面。
- 已知待优化：更改 AutoBind 勾选内容或插件后重新生成绑定耗时较长，勾选范围大时尤其明显。

## 0.3.0 · UE 5.7.4–5.8.4

### 版本支持

- 当前版本支持 UE 5.7.4 和 5.8.4。
- 历史版本支持在 0.1.x（UE 5.4.4–5.8.4）；本次更新包含对其的修复。
- 更多 soloAS 信息请访问：[soloAS 首页](https://soloas.cuviss.com/zh/)、[使用文档](https://soloas.cuviss.com/docs/zh/overview.html)。

### 新增功能

- 功能模组：将玩法组织为可独立加载、卸载和更新的模组，支持随项目发布或由玩家安装。
- 在编辑器中创建模组、编辑清单和检查依赖；通过项目配置控制外部模组可使用的接口，并支持官方模组签名验证。

### 修复

- 蓝图结构体资源缺失时不再崩溃。
- 跨脚本文件继承的接口默认方法在热重载后会更新。
- 不安全的接口变更会给出明确提示，并保留现有代码。
- 修复部分插件组合在 Unity 编译下的名称冲突。
- 原生调用模块加载失败时不再导致编辑器崩溃。（也纳入 0.1.x）
- 预编译包安装到 C++ 项目后，首次构建不再重新编译 soloAS 插件。

### 其他说明

- VS Code 扩展 soloAS 0.3.0 同步发布。

## 0.2.1 · UE 5.7.4–5.8.4

### 版本支持

- 当前版本支持 UE 5.7.4 和 5.8.4。
- 历史版本支持在 0.1.x（UE 5.4.4–5.8.4）；本次更新不包含对其的修复。
- 更多 soloAS 信息请访问：[soloAS 首页](https://soloas.cuviss.com/zh/)、[使用文档](https://soloas.cuviss.com/docs/zh/overview.html)。

### 新增功能

- VS Code 中现在可以补全蓝图父类成员和接口方法，并查看相应悬停信息。
- MCP 编辑支持批量修改和显式编译；AI 助手中断后，可从 MCP 或编辑器菜单继续编译。
- VS Code 扩展市场中的 **soloAS** 扩展同步发布 0.2.1。
- VS Code 扩展新增接口和 lambda 语法支持；类型信息载入或重新打开文档后，诊断信息会刷新；lambda 回调断点可停在正确的调用帧。

### 修复

- 修复在 lambda 回调内命中断点时，调试器无法停在对应回调帧的问题。
- 修复热重载蓝图父类时可能发生的编辑器崩溃；按文档继承蓝图父类时，无需显式声明 `import`。
- 修复在同一模块内修改父接口的默认方法后热重载时，实现类无法获取新默认方法的问题。
- 修复在 Windows 上以默认 Unity 方式从源码编译插件时因名称冲突而失败的问题。

### 其他说明

- 已知问题：父接口和实现类分属不同模块时，热重载后实现类不会刷新；需要重启编辑器，或重新编译实现类所在的模块。

<!-- generated-release-heading:start -->
## 0.2.0 · UE 5.7.4–5.8.4
<!-- generated-release-heading:end -->

### 版本支持

- 当前版本支持 UE 5.7.4 和 5.8.4。
- 历史版本支持在 0.1.x（UE 5.4.4–5.8.4）；本次更新不包含对其的修复。
- 更多 soloAS 信息请访问：[soloAS 首页](https://soloas.cuviss.com/zh/)、[使用文档](https://soloas.cuviss.com/docs/zh/overview.html)。

### 新增功能

- 脚本可以实现 C++、AS 和蓝图接口；编辑器脚本还能新建接口供蓝图调用和实现；新建脚本接口暂不支持打包和预编译。
- 脚本类可以继承蓝图父类，并能调用已有蓝图对象的函数和读写其属性；脚本类继承某个蓝图期间，对该蓝图的结构性修改会受到保护。
- 脚本可以使用在项目配置中登记的蓝图结构体。
- 重写原生事件时，脚本可以调用父类的原始实现。
- 委托和容器算法支持使用 lambda 及显式变量捕获。
- 在「项目设置 → 插件 → soloAS 打包」设置脚本交付方式和输出目录，通过 SoloAS 菜单跳转到设置页、UE 打包设置和项目启动器。
- 字节码打包可不分发 AS 源码并减少启动编译；半 AOT 可将适用的脚本函数编译进游戏以减少虚拟机开销。
- 命令行与 CI 可以使用项目设置和打包方案检查、执行及查询打包；soloAS 命令行打包支持 Win64。
- 通过 MCP 让 AI 查询脚本类型和工程信息、协助调试和打包，并可从 SoloAS 菜单复制项目连接配置。
- C++ 工具链功能可检测和选择可用工具链，协助准备 C++ 构建。
- SoloAS 菜单支持中文和英文。

<!-- generated-release-heading:start -->
## 0.1.3 · UE 5.4.4–5.8.4
<!-- generated-release-heading:end -->

### 版本支持

- 当前版本支持 UE 5.4.4–5.8.4。
- 更多 soloAS 信息请访问：[soloAS 首页](https://soloas.cuviss.com/zh/)、[使用文档](https://soloas.cuviss.com/docs/zh/overview.html)。

### 新增功能

- soloAS 菜单新增「关于 soloAS」「检查更新」与一键更新，方便查看版本和更新；更新会保留插件内用户配置，失败时自动回滚。
- 补齐部分 UE 原生插件的脚本 API，包括 TextureGraph 和 ChaosCloth，并对齐相关函数的引用参数和返回值，与 UE-AS fork 一致。

### 修复

- AS 脚本 API 完善：以 UE 5.8.4 时期 UE-AS fork 的 AS 插件为基准，修复少数不常用接口的细节差异；原生函数非空 FName 默认值等上游缺陷按修复后的行为提供。
- 修复调用原生函数时，引用与输出参数未直接传递调用方地址、非 const 裸引用参数的输入值丢失，可能导致崩溃的问题。
- 修复导出脚本文档后编辑器关闭时可能发生崩溃的问题。
- 修复脚本基类在 default 中设置原生属性、蓝图子类覆盖该属性时，实例错误使用脚本默认值的问题；蓝图覆盖现可正常生效。
- 修复在编辑器中删除或恢复脚本文件、反复热重载时旧脚本模块不断累积的问题。删除父类后再新建其蓝图子类对象不再崩溃，并会应用仍存在的脚本祖先的默认值。
- 修复脚本 Actor 类使用 default 设置组件或属性时，蓝图子类对继承组件和属性的修改未正确出现在放置和生成的实例上的问题，与 UE-AS fork 一致。修复前已保存的关卡可能已写入旧值，需要在关卡里重新检查这些属性。
- 修复脚本类继承 Widget 或动画蓝图时，蓝图设计器或动画图功能可能缺失的问题。
- 修复 macOS 编辑器中脚本类重定向识别异常的问题（仅影响 macOS）。
- 修复项目测试配置无法覆盖插件默认值的问题。
- 修复打包时脚本源码存放方式与 UE-AS fork 不一致的问题。
- 修复脚本省略原生函数的非空 FName 默认参数时可能传入空名称的问题。
- 修复原生枚举中超出有符号 8 位范围的常量未向脚本公开的问题。
- 修复部分原生函数的输出参数、常量引用、默认参数和返回引用与原生声明不一致的问题。
- 修复部分原生接口、通配函数和委托参数无法正确供脚本使用的问题。
- 修复部分编辑器类型未被发现和绑定的问题。
- 修复删除脚本类后重新创建同名类可能出现的问题。
- 修复热重载时新对象可能被误认为旧对象的问题。
- 修复热重载后调试服务器查询函数信息时可能发生崩溃的问题。
- 修复编译蓝图或加载资产后，StateTree 脚本节点可能从节点列表消失的问题。

### 变化

- 插件脚本根目录仅收集已启用且声明 `CanContainContent` 的插件；未声明该选项的插件中的 `Script` 目录不再加载，与 UE-AS fork 一致。
- `System::SetTimer` 现在要求显式传入 `bLooping`；已有脚本请补上 `true` 或 `false`，与 UE-AS fork 一致。
- 碰撞对象查询掩码改用 `int32` 和 `ObjectTypesToQuery` 字段；使用旧 `int64` 构造或 Get/Set 方法的脚本需要调整，与 UE-AS fork 一致。
- `FInputActionValue` 的 `*=` 仍会修改原值，但表达式返回副本，不再返回引用，与 UE-AS fork 一致。
- `InputModifier.ModifyRaw` 不再声明为 const；使用相关接口的脚本需要调整，与 UE-AS fork 一致。

### 移除功能

- 移除菜单中的蓝图快速调用扫描、完整重载脚本和打开日志入口（属于后续扩展功能，暂不保留）。
- 启动时不再自动提示引擎版本为空的资产（冗余，暂不保留）。
- 移除脚本单元隔离及自动命名空间和单元依赖规则（属于后续扩展功能，暂不保留）。
- 移除旧版蓝图导入配置（属于后续扩展功能，暂不保留）。普通脚本中的 Lambda 不受影响。
- 移除可选的原生属性保留配置（属于后续扩展功能，暂不保留）。
- 移除编辑器脚本接口 `Editor::ImportObjectText`（冗余，暂不保留）。
- 移除了若干面向扩展开发者的内部接口，普通脚本不受影响（属于后续扩展功能，暂不保留）。
- 脚本类实现 C++ 接口但没有重写其中某个函数时，通过接口调用该函数不再自动执行 C++ 的默认实现，而会报错（与 UE-AS fork 一致）。

## 0.1.2 · UE 5.8.4

### 版本支持

- 当前版本支持 UE 5.8.4。
- 更多 soloAS 信息请访问：[soloAS 首页](https://soloas.cuviss.com/zh/)、[使用文档](https://soloas.cuviss.com/docs/zh/overview.html)。

### 新增功能

- 同步 UE-AS fork 最新改动，新增 64 位整数取整等数学函数。

### 修复

- 修复编辑器中隐藏函数设置不生效的问题。

## 0.1.1 · UE 5.8.3

### 版本支持

- 当前版本支持 UE 5.8.3。
- 更多 soloAS 信息请访问：[soloAS 首页](https://soloas.cuviss.com/zh/)、[使用文档](https://soloas.cuviss.com/docs/zh/overview.html)。
