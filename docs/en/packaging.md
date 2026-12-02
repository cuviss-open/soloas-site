# Packaging

## Package from the editor menu

The three menu commands open their corresponding UE pages:

1. **SoloAS → soloAS Packaging Settings** opens the project settings page for soloAS script delivery, caches and static bindings.
2. **SoloAS → UE Packaging Settings** opens UE's Packaging settings page for the target platform, maps, cooked content and Pak/IoStore options.
3. **SoloAS → Package Project…** opens UE Project Launcher, where you configure and start packaging, monitor progress or cancel the task.

## Bytecode packaging

Bytecode packaging lets you ship precompiled caches without the main AS source and reduces preprocessing and compilation at startup. Scripts still run in the VM; use semi-AOT below when you need faster execution. Cache data can be analyzed and does not provide encryption or reverse-engineering protection.

Choose “Bytecode” under **Project Settings → Plugins → soloAS Packaging**, then run `clean-cache` followed by `generate-precompiled` with the [command-line tool](#packaging-from-scripts-and-ci) below, using the same configuration and profile for both. The generated `Saved/SoloASDeveloperTools/Packaging/<generation job ID>/Generated/Script/` folder should contain `Binds.Cache`, `Binds.Cache.Headers` and `PrecompiledScript.Cache`. Core extensions are on by default; also keep generated companion files such as `CoreExtensions.packaging.json`. Run `run` to finish packaging, then run `python <Tool> --project <Game.uproject> check-package --path <package directory> --mode bytecode --json` (`<Tool>` is the packaging command-line tool; see [Packaging from scripts and CI](#packaging-from-scripts-and-ci) for its location) and regenerate files if it reports missing or incompatible data.

- **How they get into the package**: when all three core caches exist and are non-empty, a Shipping build stages them by default without the project `.as` sources. Also keep the generated companion files required by enabled features.
- **Cache and exe do not match**: a package without source reports `ASR-PRECOMPILED-NO-SOURCE: No compatible precompiled script cache and no script source files are available.`, and the maintainer must publish a matching cache. `Loaded angelscript precompiled data was for a different build configuration. Discarding all precompiled data.` means the cache was generated with another configuration.

## Semi-AOT packaging (static JIT)

Semi-AOT can make some script functions run faster, at the cost of longer builds and a larger executable.

In **Project Settings → Plugins → soloAS Packaging**, choose "Semi-AOT". Run `clean-cache` and `generate-precompiled`, then run `python <Tool> --project <Game.uproject> sync-jit --profile <profile name> --json` to sync the JIT C++. Use the same configuration and profile for all three steps, then run `run` to build the Game and package it. Then run `python <Tool> --project <Game.uproject> check-package --path <package directory> --mode semi_aot --json` to check that the JIT consumer module is linked into the exe and the package contains matching caches.

- **Cache and the exe's JIT do not match**: you see `Loaded angelscript precompiled data does not match the transpiled C++ in the game binary. Transpiled code will not be used!` and the bytecode in the cache is used instead, which mainly affects performance. When a module cache set does not match, the whole set may be invalidated.

## Packaging from scripts and CI

Use the `soloas_package.py` command-line tool shipped with the plugin to read or change settings, manage profiles, precheck and check packages, package and query results. `<Tool>` is `Build/PackagingTool/soloas_package.py` in the installed plugin.

Running packaging requires native Python on Windows and an installed Win64 engine, and currently supports Win64 targets only. `--profile` selects a saved profile; omit it to use project settings and defaults. List the available profiles first, then replace `<profile name>` with one you saved. To use project settings, remove `--profile <profile name>`.

```text
python <Tool> --project <Game.uproject> profiles list --json
python <Tool> --project <Game.uproject> config read --platform Win64 --json
python <Tool> --project <Game.uproject> precheck --profile <profile name> --json
python <Tool> --project <Game.uproject> clean-cache --profile <profile name> --json
python <Tool> --project <Game.uproject> generate-precompiled --profile <profile name> --json
python <Tool> --project <Game.uproject> run --profile <profile name> --json
python <Tool> --project <Game.uproject> status --job <id> --json
```

To save a repeatable named profile before running it:

```text
python <Tool> --project <Game.uproject> profiles save --name Shipping-bytecode --overrides '{"configuration":"Shipping","deliveryMode":"bytecode"}' --json
python <Tool> --project <Game.uproject> run --profile Shipping-bytecode --json
```

Replace angle-bracketed arguments with real paths or names, for example `D:/MyGame/MyGame.uproject`. `precheck` reports configuration, optional toolchain probing and pending checks; `run` performs the full checks before building.

The script returns structured progress and results that CI can read. A configuration write returns the diff of what changed; every run records its profile and input version so it can be reviewed and rebuilt.

## Let AI prepare and run packaging

Packaging through MCP also requires native Windows Python and an installed Win64 engine, and supports Win64 targets only. After connecting in **SoloAS → AI-assisted development**, tell the AI your delivery goal, for example “create a Windows Shipping bytecode profile, check the configuration and package”. The AI can read settings with `soloas_package_config`, precheck with `soloas_package_precheck`, start packaging with `soloas_package_run` and query progress with `soloas_package_status`. It can also show configuration changes, save a profile, locate a failed stage and report the result.

Configuration writes, profile saves and cancellation use `soloas_package_config_write`, `soloas_package_profiles_save` and `soloas_package_cancel`. MCP and CLI use the same packaging flow and project defaults saved by the native settings page.

## Hot update Mods

- **External FeatureMod update**: a feature unit that is installed, updated and removed independently.
- **ModKit hot patch**: the maintainer sends function-body fixes to an existing game; off by default (`bEnableHotPatch=false`).

**External FeatureMod update**

1. The author creates the Mod with **SoloAS → FeatureMods → Create FeatureMod**, writes `Script/`, raises the version and delivers the update package as [Feature Mods](dynamic-modules.md) requires.
2. When packaging the game, deploy external `FeatureMods/...` as separate files outside the Pak. External Mod scripts are not compiled into the main game's static JIT.
3. The player puts the complete package in the game root's `FeatureMods/<name>/` and restarts the game, or installs it with the game's installer.
4. Same-process update: verify, then request a hot reload of that Mod; in the editor this is **SoloAS → FeatureMods → Hot reload**.

**ModKit hot patch**

1. In `Config/DefaultEngine.ini`, under `[/Script/AngelscriptModKit.ModKitSettings]`, set `bEnableHotPatch=true` and configure the trusted public key.
2. Build the patch from the same script baseline as the target game, changing function bodies only, then precheck it; you must get `MODKIT_PRECHECK_VERDICT verdict=PASS`:

   ```powershell
   & "$UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" $Project -run=ModKitPatchPrecheck "-PatchDir=<patch directory>" -unattended -nocrashreports -NoMessaging -NullRHI
   ```

3. Sign the patch manifest and publish it to a trusted feed; the version cannot be lower than one already accepted.
4. In the game, first run `ModKit.Patch.FetchApply <feed>` to fetch, verify and stage, and after you see `MODKIT_PATCH_STAGED` run `ModKit.Patch.Apply <PatchId>`. Success prints `MODKIT_PATCH_APPLIED`.

- **What can be hot updated**: function bodies. Changes to properties, type layout or function signatures are rejected with `reason=structural-required`, and the old code stays.
- **Valid for this session only**: a hot patch is not replayed after a restart; fold the fix into a later official release.
- **Partial application**: `MODKIT_PATCH_APPLIED_PARTIAL` means part of it has already swapped in; stop distributing that patch, restart to return to the baseline, then publish a fix that changes function bodies only.
