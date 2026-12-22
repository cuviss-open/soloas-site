# Feature overview

## Angelscript (Plugin core)

### Script language and types

| Feature | Description |
| --- | --- |
| Script classes, Actors and components, script structs | Define script types in AngelScript and use Unreal reflection properties and structs. (from the UE-AS fork) |
| Conditional compilation preprocessor | Use directives such as `#if` to compile script code for selected build conditions. (from the UE-AS fork) |
| Function libraries and mixins | Use function libraries and mixins that extend Unreal types in script. (from the UE-AS fork) |

### Blueprint interoperability

| Feature | Description |
| --- | --- |
| Blueprint interoperability | Let scripts and Blueprints work together, with Blueprints inheriting script classes, calling script functions and responding to script events. (from the UE-AS fork) |

### Editing, debugging and editor integrations

| Feature | Description |
| --- | --- |
| Editor hot reload | Hot reload scripts in the editor when saved, with changes taking effect immediately in PIE. (from the UE-AS fork) |
| VS Code editing and debugging | With the soloAS extension for VS Code (Hazelight’s original Unreal Angelscript extension also works), get completion, diagnostics, code navigation, breakpoints and variable inspection. (from the UE-AS fork) |
| UMG integration | Use script support in UMG. (from the UE-AS fork) |
| StateTree integration | Use script nodes in StateTree. |
| AI Graph integration | Use script nodes in AI Graph. |

### Script testing and coverage

| Feature | Description |
| --- | --- |
| Code coverage | Measure which script lines run and generate coverage reports. (from the UE-AS fork) |
| Script unit tests | Write and run AngelScript unit tests in the project. (from the UE-AS fork) |

### Object lifetime and script caches

| Feature | Description |
| --- | --- |
| [Object lifetime safeguards](core.md#key-differences-and-improvements) | Fix a case where the same script object's destructor could run twice during garbage collection or hot reload. |
| [Precompiled cache diagnostics](core.md#key-differences-and-improvements) | Reject a truncated or corrupted precompiled script cache with a clear error. |

### Unreal Engine and editor support

| Feature | Description |
| --- | --- |
| [Stock UE plugin integration](core.md#key-differences-and-improvements) | Use AngelScript as a project plugin on unmodified Unreal Engine without building a custom engine. |

## Core extensions

| Feature | Description |
| --- | --- |
| [UE interfaces](extensions.md#ue-interfaces) | Define and use UE interfaces in script. |
| [Blueprint inheritance](extensions.md#blueprint-inheritance) | Inherit Blueprint classes and call their functions or access variables. |
| [Blueprint structs](extensions.md#blueprint-structs) | Use mapped Blueprint structs in script. |
| [Call the parent implementation of native events](extensions.md#call-the-parent-implementation-of-native-events) | Call a native event’s parent implementation from script. |
| [Lambdas for delegates and container algorithms](extensions.md#lambdas-for-delegates-and-container-algorithms) | Use lambdas with captures for delegates and container algorithms. |
| [Reclaim removed script classes](extensions.md#reclaim-removed-script-classes) | Reclaim removed script classes with no live instances after reload. |
| [Turn features off as needed](extensions.md#turn-features-off-as-needed) | Turn off extensions you do not need in configuration. |

## Feature Mods

| Feature | Description |
| --- | --- |
| [Usage](dynamic-modules.md#usage) | Create, check and use Feature Mods in the editor. |
| [Mod configuration: FeatureMod.json](dynamic-modules.md#mod-configuration-featuremodjson) | Configure a Mod’s version, dependencies and Blueprint mappings in its manifest. |
| [Signing official Mods and restricting player Mods](dynamic-modules.md#signing-official-mods-and-restricting-player-mods) | Understand Mod origins, permissions and trust settings. |

## Manual binding core

| Feature | Description |
| --- | --- |
| [FAny: store and retrieve values of different types](core-manual-bindings.md#fany-store-and-retrieve-values-of-different-types) | Store and retrieve values of different types. |
| [Pointers: the three smart pointers plus raw pointers](core-manual-bindings.md#pointers-the-three-smart-pointers-plus-raw-pointers) | Use smart and raw pointers in script. |
| [Async and multithreading: write async tasks freely and schedule parallel threads simply](core-manual-bindings.md#async-and-multithreading-write-async-tasks-freely-and-schedule-parallel-threads-simply) | Run background tasks or parallel computations. |
| [Async: TTask](core-manual-bindings.md#async-ttask) | Start a background task with TTask. |
| [Multithreading: ParallelFor](core-manual-bindings.md#multithreading-parallelfor) | Run independent computations in parallel with ParallelFor. |
| [Native delegates](core-manual-bindings.md#native-delegates) | Bind native UE delegates and register callbacks. |
| [Common manual UE bindings](core-manual-bindings.md#common-manual-ue-bindings) | Use common object, animation, navigation, UI and asset APIs. |
| [Data table row types](core-manual-bindings.md#data-table-row-types) | Set the row type of an empty data table. |
| [Gameplay Tag event handles](core-manual-bindings.md#gameplay-tag-event-handles) | Register and unsubscribe from Gameplay Tag events. |

## Auto binding

| Feature | Description |
| --- | --- |
| [Choose what to bind](auto-binding.md#choose-what-to-bind) | Check the engine modules and plugins to generate interfaces for. |
| [Generate and compile bindings](auto-binding.md#generate-and-compile-bindings) | Call the new interfaces from script after compiling. |
| [Override C++ virtual functions in script](auto-binding.md#override-c-virtual-functions-in-script) | Register C++ virtual functions, then override them in script classes so engine calls run your script. |
| [When an interface is missing in script](auto-binding.md#when-an-interface-is-missing-in-script) | Check why a script cannot find an interface. |

## Manual binding packs

| Feature | Description |
| --- | --- |
| [GAS: write abilities and attributes in script](manual-binding-packs.md#gas-write-abilities-and-attributes-in-script) | Write abilities and attributes in script. |
| [Enhanced Input: respond to input in script](manual-binding-packs.md#enhanced-input-respond-to-input-in-script) | Respond to input in script. |
| [SoloASPacks: add bindings for features you use](manual-binding-packs.md#soloaspacks-add-bindings-for-features-you-use) | Enable binding packs for other features as needed. |

## Packaging

| Feature | Description |
| --- | --- |
| [Package from the editor menu](packaging.md#package-from-the-editor-menu) | Open packaging settings and tools from the editor menu. |
| [Bytecode packaging](packaging.md#bytecode-packaging) | Generate and ship precompiled script caches. |
| [Semi-AOT packaging (static JIT)](packaging.md#semi-aot-packaging-static-jit) | Compile eligible script functions into the game. |
| [Packaging from scripts and CI](packaging.md#packaging-from-scripts-and-ci) | Prepare and run packaging from the command line or CI. |
| [Let AI prepare and run packaging](packaging.md#let-ai-prepare-and-run-packaging) | Let AI help configure and run packaging. |
| [Hot update Mods](packaging.md#hot-update-mods) | Package Mod fixes for a released game. |

## SoloAS menu

| Feature | Description |
| --- | --- |
| [Resave assets with empty engine version](soloas-menu.md#resave-assets-with-empty-engine-version) | Resave assets whose engine version is empty. |
| [Fix assets affected by load-time rebinding](soloas-menu.md#fix-assets-affected-by-load-time-rebinding) | Fix assets affected by load-time rebinding. |
| [About soloAS](soloas-menu.md#about-soloas) | View information about soloAS. |
| [Check for updates](soloas-menu.md#check-for-updates) | Check for soloAS updates. |

## AI-assisted development

| Feature | Description |
| --- | --- |
| [Humans: view and write in VS Code](ai-assisted.md#humans-view-and-write-in-vs-code) | View and write scripts in VS Code. |
| [AI: assist development through MCP](ai-assisted.md#ai-assist-development-through-mcp) | Let AI query the project and assist development through MCP. |
| [Copy this to the AI so it helps configure](ai-assisted.md#copy-this-to-the-ai-so-it-helps-configure) | Copy a prompt into your AI coding tool so it helps set up your local project. |
| [What MCP provides](ai-assisted.md#what-mcp-provides) | Query APIs and project information, inspect diagnostics, make batch script edits, and use packaging and debugging tools. |

## Environment setup and quick start

| Feature | Description |
| --- | --- |
| [C++ toolchain](requirements.md#c-toolchain) | Install and select a C++ toolchain. |
| [Code editor](requirements.md#code-editor) | Configure VS Code for script editing. |
