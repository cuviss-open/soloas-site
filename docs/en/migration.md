# Migrating an existing AS project

## 1. Back up the project

Copy the complete project and migrate the copy; keep `Script/`, `Config/` and `Content/`, and keep the working original for comparison.

## 2. Switch to stock Unreal Engine

In the backup copy, choose a supported stock Unreal Engine patch version and switch the `.uproject` engine association to it (right-click the `.uproject` and choose **Switch Unreal Engine version**, or edit `EngineAssociation`). Pure AS/Blueprint projects only need the engine association changed; C++ projects must also regenerate project files with that engine. Keep the old fork project and engine for comparison.

## 3. Install the plugin

Remove duplicate old UE-AS plugins only from the migration copy and the target stock engine plugin folders; leave the old fork project and engine untouched for comparison. Then install the soloAS plugin into the project or target engine; see the [quick start](requirements.md#quick-start) for how.

## 4. Enable the plugins

Confirm that soloAS core scripting support is enabled. Enable GAS and Enhanced Input as needed.

## 5. Fix compile problems

1. **Rebuild the project** and check script compilation errors. For missing APIs, confirm that the corresponding plugins and binding packs are enabled, then adjust scripts using the [API differences](api-differences.md). Before shipping, regenerate caches as described in [Packaging](packaging.md).
2. **Fix asset warnings**: for `Asset has been saved with empty engine version`, use SoloAS → Resave assets with empty engine version. The action saves those assets itself; when it finishes, check loading again.

## 6. Run the project and test for real

In PIE, check the Blueprint inheritance, hot reload, input and GAS features your project uses. Then launch the packaged game and verify the same gameplay flow.
