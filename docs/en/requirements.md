# Environment setup and quick start

## Environment setup

### Engine version

<!-- generated-engine-support:start -->
All soloAS 0.5.0 plugins support stock Unreal Engine 5.8.4 and 5.9.0.
<!-- generated-engine-support:end -->

UE 5.9.0 is provided with Beta support. The four core plugins (`AngelscriptRuntime`, `SoloASBridge`, `AngelscriptGAS`, `AngelscriptEnhancedInput`) cover UE 5.4–5.9.

Choose the full plugin package for your Unreal Engine version:

- **UE 5.8.4 & UE 5.9.0 (Beta)**: [soloAS v0.5.0](https://github.com/cuviss-open/soloAS/releases/tag/v0.5.0)
- **UE 5.7.4 (full prebuilt/source package)**: [soloAS v0.4.2](https://github.com/cuviss-open/soloAS/releases/tag/v0.4.2) (see [0.4.2 in the changelog](changelog.md))
- **UE 5.4–5.6 (full package)**: [soloAS v0.1.3](https://github.com/cuviss-open/soloAS/releases/tag/v0.1.3) (see [0.1.3 in the changelog](changelog.md))

See [Adaptation Differences Across Unreal Engine Versions](ue-version-differences.md) for behavior differences.

### Operating systems

- Windows 11 x64 is the primary supported and validated platform. Windows 10 is not an officially supported platform.

### C++ toolchain

C++ projects and the Windows source package need a C++ toolchain. We recommend installing Visual Studio and the components it requires by following the UE documentation [Setting Up Visual Studio for C++ Projects in Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-visual-studio-development-environment-for-cplusplus-projects-in-unreal-engine).

- The Win64 release package is built with the minimum MSVC version available for each UE version and is compatible with all MSVC versions supported by UE; install the toolchain required by the official UE instructions. A Blueprint-only project can use the prebuilt package directly in the editor. The Windows source package needs a C++ project, which must be compiled after installation.

If you cannot install Visual Studio for now, the managed Windows toolchain available since soloAS 0.2.0 can serve as a fallback for compilation and packaging launched from the editor. The **SoloAS Developer Tools** plugin must be enabled:

- Install or uninstall the managed toolchain from **SoloAS → C++ Toolchain**. The tools are downloaded from Microsoft and require acceptance of the Microsoft Build Tools and Windows SDK licenses; they are installed in the current user's directory without affecting an existing Visual Studio installation.
- Under **Project Settings → SoloAS → C++ Toolchain**, the default **Auto** uses your installed Visual Studio first and falls back to the managed toolchain only when it is unavailable; **Managed toolchain** and **My own toolchain** select the corresponding toolchain. Restart the editor after changing the selection. The [packaging](packaging.md) precheck reports toolchain status.

### Code editor

- We recommend installing the **soloAS** extension for VS Code from the [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=cuviss.soloas) or [Open VSX](https://open-vsx.org/extension/cuviss/soloas). Use the latest soloAS extension together with the latest soloAS plugins for full support for completion of Blueprint parent classes and interfaces, and for breakpoints inside lambda callbacks (see the [changelog](changelog.md)).
- You can also use Hazelight’s original Unreal Angelscript extension; see the [Hazelight documentation site](https://angelscript.hazelight.se).
- With **SoloAS Developer Tools** enabled, choose **SoloAS → Open in VS Code** in the editor. This opens a generated multi-root workspace containing the loaded project, plugin and Mod script folders, with completion, diagnostics, navigation and debugging. If you open a single `Script/` folder, the extension prompts you in the status bar to use this workspace. See [Feature Mods](dynamic-modules.md) for folder order and Mod dependency rules.
- Start the editor normally, without `-NoMessaging` or `-NoASDebugServer`, which turn off the DebugServer the extension uses.

## Quick start

1. **Create a project**: create a project with stock Unreal Engine.
2. **Copy the plugins**: download the package for your UE version ([v0.5.0](https://github.com/cuviss-open/soloAS/releases/tag/v0.5.0) for UE 5.8.4 & 5.9.0 Beta, [v0.4.2](https://github.com/cuviss-open/soloAS/releases/tag/v0.4.2) for UE 5.7.4, or [v0.1.3](https://github.com/cuviss-open/soloAS/releases/tag/v0.1.3) for UE 5.4–5.6). Extract either the prebuilt package or the source package under the project's `Plugins/`; each produces `Plugins/soloAS/`. The debug symbols package is only needed to debug or read a crash stack; extract it to the same location, replacing files. Windows 11 can extract packages directly; Windows 10 needs 7-Zip installed first. Verify the downloaded package using `SHA256SUMS` on the release page.
3. **Generate and build** (when using the source package on Windows): close the editor, right-click the `.uproject` and choose **Generate Visual Studio project files**, open the `.sln`, build `<ProjectName>Editor` for Win64 Development, then open the `.uproject`.
4. **Enable the plugins**: in the editor's Plugins window, enable all soloAS plugins except the manual binding packs. Restart the editor when prompted. Enable manual binding packs as needed, and enable their corresponding native plugins too; see [Binding Packs](manual-binding-packs.md). You can disable SoloAS Developer Tools if you do not need its in-editor toolchain management, soloAS packaging, AI-assisted development tools, or VS Code multi-root workspace.
5. **Write code**: you can then write AngelScript (`.as`) code under `<Project>/Script/`; `<Project>` stands for your project folder, such as `MyProject/Script/`. Changing a script does not need an editor restart. Your first script follows.

Save a script class that inherits `AActor` and prints text in `BeginPlay`. Once you place it in a level or spawn it from game logic, the game viewport shows "Hello from soloAS!" for a few seconds and the Output Log records the same text:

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

## Updating soloAS

**Method 1: Update from the soloAS menu (Windows official release packages)**

Official Windows prebuilt and source packages support menu updates when the installation is complete and its release manifest, which contains the checksum URL, is present. Open the project and choose **Check for updates** from the [**SoloAS** menu](soloas-menu.md). If a newer version is available, click **Update (restart editor to finish)**. After the download and verification, restart when prompted. The updater replaces the files and reopens the project.

The update keeps configuration files you modified or added in the plugin folder and lists conflicts for you to resolve. If it fails, it restores the previous version. An engine-level installation may request administrator authorization; if you decline, use Method 2.

Use Method 2 for repository checkouts, incomplete installations or installations without a release manifest.

**Method 2: Replace the installation (for all versions)**

1. Close the editor. Read the [changelog](changelog.md) and the entry for your UE version in [Adaptation Differences Across Unreal Engine Versions](ue-version-differences.md).
2. Confirm whether the actual installation root is the project's `Plugins/soloAS/` or the target engine's `<UE>/Engine/Plugins/soloAS/`, and back up custom or added files in that directory. Replace the installation in the same location: remove the existing `soloAS/` directory, then download the matching release package for your UE version ([v0.5.0](https://github.com/cuviss-open/soloAS/releases/tag/v0.5.0) for UE 5.8.4 & 5.9.0 Beta, [v0.4.2](https://github.com/cuviss-open/soloAS/releases/tag/v0.4.2) for UE 5.7.4, or [v0.1.3](https://github.com/cuviss-open/soloAS/releases/tag/v0.1.3) for UE 5.4–5.6) and extract it under the same `Plugins/` directory. Do not overwrite old files, so files removed in the new version are not left behind. If the plugins sit directly under `Plugins/`, remove the old soloAS plugin folders before extracting the new package. Merge backed-up custom configuration with the new defaults. If the editor log reports duplicate installations, remove the extra copy as described under “Plugin folders and dependencies” below.
3. If you use the source package, rebuild your C++ project.
4. Open the editor, let scripts recompile automatically, and check the output log.

Your project's own configuration is stored in its `Config/` folder and is unaffected by plugin updates.

## Plugin folders and dependencies

You can also install the plugins under `<UE>/Engine/Plugins/` for several projects using that engine; a project-level install makes version pinning easier. Do not install the same plugin in both the engine and the project, or leave duplicate copies in the project.

`StateTree` is optional; enable it only when the project uses its functionality.

When you use the source package, or after changing a plugin's C++, close the editor, regenerate the project files and rebuild the Editor target, then start the editor. In the command, replace `<UE>`, `<ProjectName>` and `<Project>` with the engine folder, project name and project folder, such as `C:/UnrealEngine`, `MyGame` and `D:/MyGame`. The equivalent command-line build:

```bat
"<UE>\Engine\Build\BatchFiles\Build.bat" <ProjectName>Editor Win64 Development -Project="<Project>\<ProjectName>.uproject" -NoUBA -NoMessaging
```

Common messages:

- Duplicate install: `The same version (v1) of plugin 'Angelscript' exists at '<first path>' and '<second path>' - second location will be ignored.`; remove the extra copy.
- Missing dependency: check that the release package is complete and extract the plugins with their original folder structure.
- Missing module: `Plugin 'Angelscript' failed to load because module 'AngelscriptCode' could not be found.  Please ensure the plugin is properly installed, otherwise consider disabling the plugin for this project.`; regenerate the project files and build the Editor.
- Mismatched version: `Plugin 'Angelscript' failed to load because module 'AngelscriptCode' does not appear to be compatible with the current version of the engine.  The plugin may need to be recompiled.`; recompile with the current engine.

## Binding components and tools

Use matching plugins from the same release. The manual binding core provides common interfaces; [AutoBind](auto-binding.md) generates more for the project's selection; [binding packs](manual-binding-packs.md) provide interfaces for specific systems as needed. AutoBind and the packs are for stock Unreal Engine + soloAS, not installations of the UE-AS fork.
