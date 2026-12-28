# Changelog

Direct release packages by Unreal Engine version: UE 5.8.4 & UE 5.9.0 (Beta) → [v0.5.0](https://github.com/cuviss-open/soloAS/releases/tag/v0.5.0); UE 5.7.4 (full package) → [v0.4.2](https://github.com/cuviss-open/soloAS/releases/tag/v0.4.2); UE 5.4–5.6 (full package) → [v0.1.3](https://github.com/cuviss-open/soloAS/releases/tag/v0.1.3). See [Environment setup](requirements.md) for details.

## 0.5.0 · UE 5.8.4–5.9.0

### Version support

- All plugins support stock UE 5.8.4 and UE 5.9.0 (Beta support), with prebuilt Win64 packages and debug symbols for both versions.
- The four core plugins (`AngelscriptRuntime`, `SoloASBridge`, `AngelscriptGAS`, and `AngelscriptEnhancedInput`) cover UE 5.4–5.9. For earlier UE versions needing full plugin packages, see 0.4.x (UE 5.7.4–5.8.4) or 0.1.x (UE 5.4.4–5.8.4).
- For more about soloAS, visit: [soloAS home](https://soloas.cuviss.com/), [Docs](https://soloas.cuviss.com/docs/en/overview.html).

### New features

- Added Beta support for stock Unreal Engine 5.9.0 across all soloAS plugins, including editor workflows, packaged games, AutoBind, and Feature Mods.
- Added `TOptional` parameter support for `UFUNCTION` bindings.
- Added script bindings for `FFloatInterval`, `FInt32Interval`, and `GetAttachParentActorOfClass`.
- Added shared editor menu section support and the `-as-verify-precompilation` command-line option to verify precompiled script data.

### Changes

- Synced upstream Unreal Engine AngelScript improvements: reduced precompiled reflection memory usage and stripped `FScopeCycleCounter` scopes in Shipping builds to lower overhead.
- Deprecated direct comparisons between `FName` and `FString`, and tightened compile-time validation for RPC signatures and `DefaultComponent` declarations.
- The **soloAS** VS Code extension 0.5.0 releases alongside soloAS 0.5.0, adding dotted module paths and namespaced identifiers in `access` specifiers, constructor documentation fixes, and improved signature help.

### Other notes

- AutoBind and the binding packs are for stock Unreal Engine + soloAS, not the UE-AS fork.

## 0.4.2 · UE 5.7.4–5.8.4

### Version support

- This release supports UE 5.7.4 and 5.8.4.
- Earlier UE versions are supported by 0.1.x (UE 5.4.4–5.8.4); this release does not include fixes for it.
- For more about soloAS, visit: [soloAS home](https://soloas.cuviss.com/), [Docs](https://soloas.cuviss.com/docs/en/overview.html).

### Fixes

- Skipped full UObject garbage collection scans when no lambda slots are active.
- Fixed dynamic delegate binding when a callback takes a `const` reference parameter such as `const TArray&`.
- Allowed passing the same read-only reference variable to multiple `const` reference parameters of a native function call (for example, `const FGameplayTagRequirements&`).
- Editing comments or tooltips on a script enum now soft-reloads and updates `UEnum` tooltips in place instead of triggering a full reload.
- Fixed duplicate signature compile errors when AutoBind encounters a `const` object handle already bound manually by a project.
- Fixed in-editor updater handling when a release does not provide a prebuilt binary for the current engine version.

### Changes

- The in-editor updater now supports switching between prebuilt Win64 packages and source packages in both directions.
- AutoBind expands binding coverage to read-only value-type references on plain C++ methods, `const TWeakObjectPtr<T>&` and `const TSubclassOf<T>&` parameters, scalar typedef aliases, and registered scoped enums, and reuses dependency checks during generation to reduce refresh time.
- Core extensions now report clearer per-item reasons and reload summaries in editor diagnostics when a Blueprint reload is rejected.

### Other notes

- AutoBind and the binding packs are for stock Unreal Engine + soloAS, not the UE-AS fork.

## 0.4.1 · UE 5.7.4–5.8.4

### Version support

- This release supports UE 5.7.4 and 5.8.4.
- Earlier UE versions are supported by 0.1.x (UE 5.4.4–5.8.4); this release does not include fixes for it.
- For more about soloAS, visit: [soloAS home](https://soloas.cuviss.com/), [Docs](https://soloas.cuviss.com/docs/en/overview.html).

### New features

- Scripts can override C++ virtual functions configured in AutoBind.
- To disable the debug server, clear **Start AngelScript Debug Server** in Project Settings and restart the editor.

### Fixes

- Fixed a crash when reloading nested widgets after changing a BindWidget type or enum documentation.
- Fixed missing Blueprint subclasses in VS Code.
- Blueprint subclasses of script classes now retain template values passed to `NewObject` or `SpawnActor`.
- Fixed a crash when removing script classes after garbage collection.
- Corrected the MCP engine path and prevented background throttling from interrupting authenticated MCP connections.

### Changes

- AutoBind addresses two known issues in 0.4.0. It supports more functions with reference or pointer parameters and reference, pointer or smart pointer returns. Refreshing bindings in the same project reuses results to save time.

### Other notes

- AutoBind and the binding packs are for stock Unreal Engine + soloAS, not the UE-AS fork.
- We force-pushed a history cleanup to remove unintended credit lines. Some commit IDs and tag targets changed. The code is unchanged.

## 0.4.0 · UE 5.7.4–5.8.4

### Version support

- This release supports UE 5.7.4 and 5.8.4.
- Earlier UE versions are supported by 0.1.x (UE 5.4.4–5.8.4); this release does not include fixes for it.
- For more about soloAS, visit: [soloAS home](https://soloas.cuviss.com/), [Docs](https://soloas.cuviss.com/docs/en/overview.html).

### New features

- Manual binding core: scripts can use dynamic types, smart pointers, asynchronous tasks and multithreaded parallel computation.
- AutoBind: tick the engine modules, engine plugins and your own C++ plugins in Project Settings to generate script APIs for them.
- SoloASPacks provides optional bindings for PCG, Niagara, Game Features, Common UI, Gameplay Abilities, Enhanced Input, Gameplay Graph, Modular Gameplay and Property Binding Utils.
- Plain C++ structs without USTRUCT can be script class properties, with Blueprint split and make, Details panel editing and saving with the asset.

### Other notes

- AutoBind and the packs are for stock Unreal Engine + soloAS, not the UE-AS fork.
- Mac is not supported for now.
- Known issue to be improved: AutoBind does not yet generate bindings for some C++ functions that take reference or pointer parameters, or that return references, pointers or smart pointers. The AutoBind settings page shows why each one was skipped under Binding declarations.
- Later releases will extend binding coverage to more C++ APIs.
- Known issue to be improved: regenerating bindings after changing the AutoBind selection or plugins takes a long time, especially with a large selection.

## 0.3.0 · UE 5.7.4–5.8.4

### Version support

- This release supports UE 5.7.4 and 5.8.4.
- Earlier UE versions are supported by 0.1.x (UE 5.4.4–5.8.4); this release includes fixes for it.
- For more about soloAS, visit: [soloAS home](https://soloas.cuviss.com/), [Docs](https://soloas.cuviss.com/docs/en/overview.html).

### New features

- Feature Mods: organize gameplay into independently loadable, unloadable and updatable mods, distributed with the project or installed by players.
- Create mods, edit manifests and check dependencies in the editor; configure which APIs external mods can use and verify official mod signatures.

### Fixes

- Missing Blueprint struct assets no longer cause a crash.
- Interface default methods inherited across script files now update after hot reload.
- Unsafe interface changes now produce a clear message and preserve existing code.
- Fixed name collisions in Unity builds with certain plugin combinations.
- A native call module failing to load no longer causes the editor to crash. (also in 0.1.x)
- Installing the prebuilt package into a C++ project no longer recompiles the soloAS plugins on the first build.

### Other notes

- The soloAS VS Code extension 0.3.0 releases alongside.

## 0.2.1 · UE 5.7.4–5.8.4

### Version support

- This release supports UE 5.7.4 and 5.8.4.
- Earlier UE versions are supported by 0.1.x (UE 5.4.4–5.8.4); this release does not include fixes for it.
- For more about soloAS, visit: [soloAS home](https://soloas.cuviss.com/), [Docs](https://soloas.cuviss.com/docs/en/overview.html).

### New features

- VS Code can now complete Blueprint parent members and interface methods and show their hover information.
- MCP editing supports batch changes and explicit compilation. If an AI assistant is interrupted, compilation can resume from MCP or the editor menu.
- The **soloAS** extension on the Visual Studio Code Marketplace is releasing alongside soloAS 0.2.1.
- The VS Code extension adds interface and lambda syntax support. Diagnostics refresh after type information loads or a document is reopened, and breakpoints in lambda callbacks stop in the correct call frame.

### Fixes

- Fixed breakpoints inside lambda callbacks failing to stop in the corresponding callback frame.
- Fixed a possible editor crash when hot reloading a Blueprint parent. Script classes can inherit a Blueprint parent as documented without declaring an explicit `import`.
- Fixed implementation classes not receiving updated default methods after changing a parent interface's default method and hot reloading within the same module.
- Fixed builds failing on name collisions when compiling the plugins from source on Windows with default Unity builds.

### Other notes

- Known issue: When the parent interface and implementation class are in different modules, hot reload does not refresh the implementation class. Restart the editor or recompile the module containing the implementation class.

<!-- generated-release-heading:start -->
## 0.2.0 · UE 5.7.4–5.8.4
<!-- generated-release-heading:end -->

### Version support

- This release supports UE 5.7.4 and 5.8.4.
- Earlier UE versions are supported by 0.1.x (UE 5.4.4–5.8.4); this release does not include fixes for it.
- For more about soloAS, visit: [soloAS home](https://soloas.cuviss.com/), [Docs](https://soloas.cuviss.com/docs/en/overview.html).

### New features

- Scripts can implement C++, AS and Blueprint interfaces; editor scripts can also declare interfaces for Blueprints to call and implement; packaging and precompilation of newly declared script interfaces are not yet supported.
- Script classes can inherit Blueprint parents and call functions or read and write properties on existing Blueprint objects; while a script class inherits a Blueprint, structural edits to that Blueprint are protected.
- Scripts can use Blueprint structs registered in project configuration.
- Scripts overriding native events can call the original parent implementation.
- Delegates and container algorithms support lambdas with explicit variable captures.
- Configure script delivery and output in Project Settings → Plugins → soloAS Packaging, and use the SoloAS menu to open those settings, UE packaging settings and the Project Launcher.
- Bytecode packaging can omit AS source and reduce startup compilation; semi-AOT can compile eligible script functions into the game to reduce virtual machine overhead.
- The command line and CI can use project settings and packaging profiles to check, run and inspect packaging; soloAS command-line packaging supports Win64.
- MCP lets AI query script types and project information and assist with debugging and packaging; the project connection configuration can be copied from the SoloAS menu.
- C++ toolchain tools can detect and select an available toolchain to help prepare C++ builds.
- The SoloAS menu supports Chinese and English.

<!-- generated-release-heading:start -->
## 0.1.3 · UE 5.4.4–5.8.4
<!-- generated-release-heading:end -->

### Version support

- This release supports UE 5.4.4–5.8.4.
- For more about soloAS, visit: [soloAS home](https://soloas.cuviss.com/), [Docs](https://soloas.cuviss.com/docs/en/overview.html).

### New features

- The soloAS menu adds About soloAS, Check for updates, and one-click updating for easier version checks and updates; updates preserve user settings inside plugins and roll back automatically on failure.
- Expanded script access to native UE plugin APIs, including TextureGraph and ChaosCloth, and aligned reference arguments and return values (matches UE-AS fork).

### Fixes

- AS scripting API improvements: based on the UE 5.8.4-era AS plugin from the UE-AS fork, details of a few rarely used interfaces have been aligned; upstream defects such as non-empty FName defaults are corrected.
- Fixed native function calls not passing reference and output arguments at the caller’s address and losing input values for non-const bare references, which could cause crashes.
- Fixed a possible editor crash on exit after exporting script documentation.
- Fixed Blueprint subclass overrides of native properties being replaced by script defaults when the script base class sets the same property in a default statement.
- Fixed old script modules accumulating when script files are deleted or restored and hot reload is repeated in the editor. Creating an object of a Blueprint subclass after its parent class is deleted no longer crashes and now applies defaults from remaining script ancestors.
- Fixed Blueprint subclass edits to inherited components and properties not appearing correctly on placed and spawned instances when a script Actor class sets components or properties with default. This now matches the UE-AS fork. Levels saved before the fix may contain old values; please recheck these properties in the level.
- Fixed possible loss of the Blueprint Designer or animation graph when scripting classes inherit from Widget or animation Blueprints.
- Fixed script class redirect recognition in the macOS editor (macOS only).
- Fixed project test settings failing to override plugin defaults.
- Fixed how script sources are placed during packaging to match the UE-AS fork.
- Fixed omitted non-empty FName default arguments on native functions being passed as empty names.
- Fixed native enum constants outside the signed 8-bit range not being exposed to scripts.
- Fixed output parameters, const references, default parameters, and reference returns of some native functions differing from their native declarations.
- Fixed some native interfaces, wildcard functions, and delegate parameters not being correctly available to scripts.
- Fixed some editor types not being discovered and bound.
- Fixed issues when recreating a deleted script class with the same name.
- Fixed new objects potentially being mistaken for old ones during hot reload.
- Fixed possible debug server crashes when querying function information after hot reload.
- Fixed StateTree script nodes potentially disappearing from the node list after compiling Blueprints or loading assets.

### Changes

- Plugin script roots are collected only from enabled plugins declaring `CanContainContent`; `Script` directories in plugins without that declaration are no longer loaded, matching the UE-AS fork.
- `System::SetTimer` now requires an explicit `bLooping` argument; add `true` or `false` to existing scripts, matching the UE-AS fork.
- Collision object query masks now use `int32` and the `ObjectTypesToQuery` field; scripts using the old `int64` constructor or Get/Set methods need adjustment, matching the UE-AS fork.
- `FInputActionValue` `*=` still modifies the original value, but the expression now returns a copy instead of a reference, matching the UE-AS fork.
- `InputModifier.ModifyRaw` is no longer declared const; scripts using the interface need adjustment, matching the UE-AS fork.

### Removed features

- Removed Blueprint quick call scanning, Full reload scripts, and Open log from the menu (extension feature, not kept for now).
- Assets with an empty engine version no longer trigger an automatic startup notice (redundant, not kept for now).
- Removed script unit isolation, automatic namespaces, and unit dependency rules (extension feature, not kept for now).
- Removed the old Blueprint import configuration (extension feature, not kept for now). Ordinary script Lambdas are unaffected.
- Removed the optional native property preservation configuration (extension feature, not kept for now).
- Removed the `Editor::ImportObjectText` editor scripting interface (redundant, not kept for now).
- Removed several internal interfaces for extension developers. Ordinary scripts are unaffected (extension feature, not kept for now).
- When a script class implements a C++ interface but does not override a function, calling that function through the interface now reports an error instead of running the C++ default implementation, matching the UE-AS fork.

## 0.1.2 · UE 5.8.4

### Version support

- This release supports UE 5.8.4.
- For more about soloAS, visit: [soloAS home](https://soloas.cuviss.com/), [Docs](https://soloas.cuviss.com/docs/en/overview.html).

### New features

- Includes the latest UE-AS fork updates, including new math functions such as 64-bit integer rounding.

### Fixes

- Fixed editor settings for hiding functions.

## 0.1.1 · UE 5.8.3

### Version support

- This release supports UE 5.8.3.
- For more about soloAS, visit: [soloAS home](https://soloas.cuviss.com/), [Docs](https://soloas.cuviss.com/docs/en/overview.html).
