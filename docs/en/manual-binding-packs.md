# Manual binding packs

Enable a binding pack when the project uses the matching gameplay system.

## GAS: write abilities and attributes in script

Enable `AngelscriptGAS` to write Gameplay Abilities in script and use ability-system attributes, higher-level gameplay classes and script interfaces. For more native GAS APIs or mixins, also enable `AngelscriptGameplayAbilitiesBindings` in SoloASPacks.

The GAS plugin is derived from the UE-AS fork counterpart, with adaptation changes; script usage matches that fork.

## Enhanced Input: respond to input in script

Enable `AngelscriptEnhancedInput` when you use Input Actions and Input Mapping Contexts, and we recommend also enabling its supplement pack in SoloASPacks, `AngelscriptEnhancedInputBindings`. The Enhanced Input plugin is derived from its UE-AS fork counterpart, with adaptation changes; script usage matches that fork.

## SoloASPacks: add bindings for features you use

Enable the packs under `SoloASPacks` as needed; you do not need them all (the GAS and Enhanced Input supplement packs are described above):

| What you want to control | Binding plugin |
| --- | --- |
| PCG generation | `AngelscriptPCGBindings` |
| Niagara effects | `AngelscriptNiagaraBindings` |
| Game Features | `AngelscriptGameFeaturesBindings` |
| Common UI screens | `AngelscriptCommonUIBindings` |
| Gameplay Graph | `AngelscriptGameplayGraphBindings` |
| Modular Gameplay framework components | `AngelscriptModularGameplayBindings` |
| Reading and writing property values as strings by property path | `AngelscriptPropertyBindingUtilsBindings` |

Packs provide ready-made script calls; for calls an extra plugin still lacks, choose them with [auto binding](auto-binding.md).

## Installation and selection

Enable the matching native UE plugin with each binding pack. Use packs and the manual core from the same release. These packs are for stock Unreal Engine + soloAS, not the UE-AS fork.

After disabling a pack, [refresh project bindings](auto-binding.md), then build and restart; the same page explains how to troubleshoot missing interfaces.

For example, after enabling Gameplay Abilities and its binding pack, use a [Gameplay Tag event handle](core-manual-bindings.md#gameplay-tag-event-handles) to subscribe and unsubscribe.

After enabling PCG and its binding pack, code with a PCG context can call `SoloPCG::GetTargetActor`:

```angelscript
FPCGContext Context;
UPCGSpatialData SpatialData = nullptr;
AActor Target = SoloPCG::GetTargetActor(Context, SpatialData);
```

This empty-context example returns null; use the valid context provided by the engine during graph execution.
