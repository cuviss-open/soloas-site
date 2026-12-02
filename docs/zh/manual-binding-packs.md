# 手工绑定包

项目用到对应玩法系统时，再启用相应绑定包。

## GAS：用脚本写技能和属性

使用 Gameplay Ability System 时，启用 `AngelscriptGAS`，即可在脚本中编写 Gameplay Ability，并使用技能系统属性、高层玩法类和脚本接口。需要更多原生 GAS API 或 mixin 时，再启用 SoloASPacks 中的 `AngelscriptGameplayAbilitiesBindings`。

GAS 插件源自 UE-AS fork，包含适配改动；脚本用法与该 fork 一致。

## Enhanced Input：在脚本里响应输入

使用 Input Action 和 Input Mapping Context 时启用 `AngelscriptEnhancedInput`，建议同时启用 SoloASPacks 里的补充包 `AngelscriptEnhancedInputBindings`。Enhanced Input 插件源自 UE-AS fork，包含适配改动；脚本用法与该 fork 一致。

## SoloASPacks：补充你正在用的功能

`SoloASPacks` 下各包按需启用，不必全开（GAS 和 Enhanced Input 的补充包见上文）：

| 你要控制的内容 | 绑定插件 |
| --- | --- |
| PCG 生成 | `AngelscriptPCGBindings` |
| Niagara 特效 | `AngelscriptNiagaraBindings` |
| Game Features | `AngelscriptGameFeaturesBindings` |
| Common UI 界面 | `AngelscriptCommonUIBindings` |
| Gameplay Graph | `AngelscriptGameplayGraphBindings` |
| Modular Gameplay 游戏框架组件 | `AngelscriptModularGameplayBindings` |
| 按属性路径以字符串读写属性 | `AngelscriptPropertyBindingUtilsBindings` |

绑定包提供现成的脚本调用；额外插件中仍未提供的调用，可用[自动绑定](auto-binding.md)选择。

## 安装与选择

启用绑定包时也启用对应的 UE 原生插件。各包与手工绑定核心使用同一发布版本；它们面向原版 Unreal Engine + soloAS，UE-AS fork 不安装这些包。

停用包后先[刷新项目绑定](auto-binding.md)，再构建并重启；缺少接口时也可按该页排错。

例如，启用 Gameplay Abilities 和其绑定包后，可使用[Gameplay Tag 事件句柄](core-manual-bindings.md#gameplay-tag-事件句柄)注册并取消订阅。

启用 PCG 和其绑定包后，可在取得 PCG 上下文的代码中使用 `SoloPCG::GetTargetActor`：

```angelscript
FPCGContext Context;
UPCGSpatialData SpatialData = nullptr;
AActor Target = SoloPCG::GetTargetActor(Context, SpatialData);
```

这个空上下文示例返回空对象；实际图执行时应使用引擎提供的有效上下文。
