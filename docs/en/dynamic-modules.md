# Feature Mods

## Introduction

Feature Mods let you write a piece of gameplay as a **FeatureMod**, called a Mod for short, that can be loaded, unloaded and updated independently. For example, put a set of challenge rules or a new gameplay mode into your own Mod.

### Where Mods sit

<svg class="ov-svg ov-wide" viewBox="0 0 1000 440" role="img" aria-label="Feature Mod layers, top to bottom: Feature Mods on top in three kinds, built-in Feature Mods (packaged with the project), official external Feature Mods (signed) and player external Feature Mods (API denylist, confirm on first load); below them Game Feature plugins, the game project, plugins (project plugins and engine plugins) and the UE engine core modules. Upper layers may depend on lower layers; lower layers must not depend on Feature Mods."><defs><marker id="ov3w" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto"><path class="ov-head" d="M0 0L8 4L0 8z"/></marker></defs><text class="ov-layer" x="0" y="40">Feature Mods</text><rect class="ov-node" x="120" y="10" width="285.333" height="50" rx="9"/><text class="ov-name sm" x="262.667" y="32" text-anchor="middle">Built-in Feature Mods</text><text class="ov-sub" x="262.667" y="50" text-anchor="middle">Packaged with the project</text><rect class="ov-node" x="417.333" y="10" width="285.333" height="50" rx="9"/><text class="ov-name sm" x="560" y="32" text-anchor="middle">Official external Feature Mods</text><text class="ov-sub" x="560" y="50" text-anchor="middle">Signed</text><rect class="ov-node" x="714.667" y="10" width="285.333" height="50" rx="9"/><text class="ov-name sm" x="857.333" y="32" text-anchor="middle">Player external Feature Mods</text><text class="ov-sub" x="857.333" y="50" text-anchor="middle">API denylist, confirm on first</text><text class="ov-sub" x="857.333" y="65" text-anchor="middle">load</text><path class="ov-arrow" d="M560 64V87" marker-end="url(#ov3w)"/><text class="ov-layer" x="0" y="122">Game Feature plugins</text><rect class="ov-node" x="120" y="92" width="880" height="50" rx="9"/><text class="ov-name sm" x="560" y="114" text-anchor="middle">Game Feature plugins</text><text class="ov-sub" x="560" y="132" text-anchor="middle">Toggleable gameplay units,</text><text class="ov-sub" x="560" y="147" text-anchor="middle">activated at runtime</text><path class="ov-arrow" d="M560 146V169" marker-end="url(#ov3w)"/><text class="ov-layer" x="0" y="204">Game project</text><rect class="ov-node" x="120" y="174" width="880" height="50" rx="9"/><text class="ov-name sm" x="560" y="196" text-anchor="middle">Game project</text><text class="ov-sub" x="560" y="214" text-anchor="middle">Project gameplay and assets</text><path class="ov-arrow" d="M560 228V251" marker-end="url(#ov3w)"/><text class="ov-layer" x="0" y="286">Plugins</text><rect class="ov-node" x="120" y="256" width="434" height="50" rx="9"/><text class="ov-name sm" x="337" y="278" text-anchor="middle">Project plugins</text><text class="ov-sub" x="337" y="296" text-anchor="middle">soloAS plugins, other project</text><text class="ov-sub" x="337" y="311" text-anchor="middle">plugins</text><rect class="ov-node" x="566" y="256" width="434" height="50" rx="9"/><text class="ov-name sm" x="783" y="278" text-anchor="middle">Engine plugins</text><text class="ov-sub" x="783" y="296" text-anchor="middle">GameplayAbilities, EnhancedInput</text><text class="ov-sub" x="783" y="311" text-anchor="middle">and more</text><path class="ov-arrow" d="M560 310V333" marker-end="url(#ov3w)"/><text class="ov-layer" x="0" y="368">UE core</text><rect class="ov-node base" x="120" y="338" width="880" height="50" rx="9"/><text class="ov-name sm" x="560" y="360" text-anchor="middle">UE engine core modules</text><text class="ov-sub" x="560" y="378" text-anchor="middle">Engine foundations</text><text class="ov-sub" x="120" y="428">↓ Upper layers may depend on lower layers</text><text class="ov-sub" x="560" y="428">✕ Lower layers must not depend on Feature Mods</text></svg>
<svg class="ov-svg ov-tall" viewBox="0 0 300 767" role="img" aria-label="Feature Mod layers, top to bottom: Feature Mods on top in three kinds, built-in Feature Mods (packaged with the project), official external Feature Mods (signed) and player external Feature Mods (API denylist, confirm on first load); below them Game Feature plugins, the game project, plugins (project plugins and engine plugins) and the UE engine core modules. Upper layers may depend on lower layers; lower layers must not depend on Feature Mods."><defs><marker id="ov3t" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto"><path class="ov-head" d="M0 0L8 4L0 8z"/></marker></defs><text class="ov-layer" x="10" y="12">Feature Mods</text><rect class="ov-node" x="10" y="20" width="280" height="46" rx="9"/><text class="ov-name sm" x="150" y="42" text-anchor="middle">Built-in Feature Mods</text><text class="ov-sub" x="150" y="60" text-anchor="middle">Packaged with the project</text><rect class="ov-node" x="10" y="74" width="280" height="46" rx="9"/><text class="ov-name sm" x="150" y="96" text-anchor="middle">Official external Feature Mods</text><text class="ov-sub" x="150" y="114" text-anchor="middle">Signed</text><rect class="ov-node" x="10" y="128" width="280" height="62" rx="9"/><text class="ov-name sm" x="150" y="150" text-anchor="middle">Player external Feature Mods</text><text class="ov-sub" x="150" y="168" text-anchor="middle">API denylist, confirm on first</text><text class="ov-sub" x="150" y="183" text-anchor="middle">load</text><text class="ov-layer" x="10" y="236">Game Feature plugins</text><rect class="ov-node" x="10" y="244" width="280" height="62" rx="9"/><text class="ov-name sm" x="150" y="266" text-anchor="middle">Game Feature plugins</text><text class="ov-sub" x="150" y="284" text-anchor="middle">Toggleable gameplay units,</text><text class="ov-sub" x="150" y="299" text-anchor="middle">activated at runtime</text><text class="ov-layer" x="10" y="352">Game project</text><rect class="ov-node" x="10" y="360" width="280" height="46" rx="9"/><text class="ov-name sm" x="150" y="382" text-anchor="middle">Game project</text><text class="ov-sub" x="150" y="400" text-anchor="middle">Project gameplay and assets</text><text class="ov-layer" x="10" y="452">Plugins</text><rect class="ov-node" x="10" y="460" width="280" height="62" rx="9"/><text class="ov-name sm" x="150" y="482" text-anchor="middle">Project plugins</text><text class="ov-sub" x="150" y="500" text-anchor="middle">soloAS plugins, other project</text><text class="ov-sub" x="150" y="515" text-anchor="middle">plugins</text><rect class="ov-node" x="10" y="530" width="280" height="62" rx="9"/><text class="ov-name sm" x="150" y="552" text-anchor="middle">Engine plugins</text><text class="ov-sub" x="150" y="570" text-anchor="middle">GameplayAbilities, EnhancedInput</text><text class="ov-sub" x="150" y="585" text-anchor="middle">and more</text><text class="ov-layer" x="10" y="638">UE core</text><rect class="ov-node base" x="10" y="646" width="280" height="46" rx="9"/><text class="ov-name sm" x="150" y="668" text-anchor="middle">UE engine core modules</text><text class="ov-sub" x="150" y="686" text-anchor="middle">Engine foundations</text><text class="ov-sub" x="10" y="714">↓ Upper layers may depend on lower layers</text><text class="ov-sub" x="10" y="733">✕ Lower layers must not depend on Feature</text><text class="ov-sub" x="10" y="748">Mods</text><path class="ov-arrow" d="M150 201V220" marker-end="url(#ov3t)"/><path class="ov-arrow" d="M150 317V336" marker-end="url(#ov3t)"/><path class="ov-arrow" d="M150 417V436" marker-end="url(#ov3t)"/><path class="ov-arrow" d="M150 603V622" marker-end="url(#ov3t)"/></svg>


Mods sit at the top. A Mod can depend on declared Mods, the game project, Game Feature Plugins and regular plugins. Those lower layers cannot depend on a Mod. There are three kinds of Mods, described below.

With default directories, the VS Code workspace orders folders as Game, regular plugins, Game Feature Plugins, Mods shipped with the project and external Mods. Plugin and Mod scripts share a script environment with the project's `Script/` scripts.

## Usage

Once the **Angelscript Mod Kit** plugin is enabled, place a Mod in the corresponding directory. There are three kinds of Mods:

- **Built-in Mods**: ship with the project as the project's own Mods and are not restricted by the player API denylist.
- **Official external Mods**: carry the project developer's signature; their permissions are the same as built-in Mods.
- **Player external Mods**: have no signed manifest, or the Key ID in the manifest is not this project's. They can be installed directly; first load requests confirmation, and they can use APIs not blocked by the denylist. The project can disable first-load confirmation.

Mods that ship with the project go in `Plugins/FeatureMods/<name>/`; Mods that players or third parties install go in `FeatureMods/<name>/` in the game root. Installing a Mod is simply copying it in and starting the game.

Create a Mod in **SoloAS → FeatureMods**:

1. Click **Create FeatureMod** and enter a unique **Stable ID**. Start with a letter and use only letters, numbers and underscores.
2. Choose an **Install root** for a Mod shipped with the project or an external Mod, then click **Create**. If no root is available, add `Plugins/FeatureMods` or `FeatureMods` under **Project Settings → SoloAS → FeatureMods → Allowed Roots** and restart the editor first.
3. Write gameplay scripts in the new Mod's `Script/` folder. The tool also creates a `.uplugin`, `FeatureMod.json`, a sample script, configuration and a readme.

The manager also lets you edit the manifest, view dependencies and run **One-click check**. Keep the directory and `.uplugin` file names identical: they form the Mod's stable name.

To create a Mod manually, set `"FeatureMod": true` in its `.uplugin` and add the following fields:

- `ExplicitlyLoaded`: set to `true` so the Mod manager controls loading.
- `BuiltInInitialFeatureState`: set to `Installed` so the Mod starts in the installed state.
- `Plugins`: add `{"Name": "GameFeatures", "Enabled": true}` to declare the GameFeatures plugin dependency.

## Mod configuration: FeatureMod.json

The configuration lives in `FeatureMod.json` at the Mod root. Start from this minimal manifest:

```json
{
  "schemaVersion": 1,
  "version": "1.0.0",
  "dependencies": { "trunkModules": [], "branches": [], "featureMods": [] },
  "BlueprintBindings": {},
  "BlueprintDependencies": []
}
```

| Field | What to fill in |
| --- | --- |
| `version` | The release version of this Mod; increase it on each update. |
| `dependencies` | What this Mod uses directly from elsewhere, in three kinds; see below. |
| `BlueprintBindings` | Give Blueprint assets names; scripts use the name, not the asset path. |
| `BlueprintDependencies` | Names of the Blueprint parents the scripts inherit. |

`dependencies` declares which things provided by others this Mod uses directly; leave an array empty when there is nothing of that kind:

- `trunkModules`: write the fixed identifier `Project` to use the project itself, or a plugin's stable ID to use scripts in an ordinary plugin. You do not need to write C++ module names; module names in older manifests still work.
- `branches`: ordinary Game Feature Plugins to use; also declare its UE dependency in the `.uplugin` `Plugins` list.
- `featureMods`: other Mods to use.

List exactly what you use directly: indirect dependencies do not grant a right to reference them; a missing or circular dependency makes the affected Mods rejected without affecting unrelated ones. Each name must match a plugin or Mod that really exists in the project, and any plugin you use must be enabled.

## Signing official Mods and restricting player Mods

A signature marks a Mod as official. A Mod whose signed manifest uses this project's Key ID but fails verification is rejected; it is not loaded as a player external Mod instead. A damaged or unparsable manifest is rejected too.

Official external Mods need the author and the project developer to work together. The Sign button in the FeatureMods window provides instructions; signing is performed with an external tool:

1. The author creates `FeatureMods/<name>/` with a `.uplugin` marked `"FeatureMod": true`, a `FeatureMod.json` and all the files.
2. The project developer sets the Ed25519 public key (`PatchPublicKeyBase64`) and the Key ID (`PatchVerifyKeyId`) in the ModKit settings in `DefaultEngine.ini`. A Shipping build compiles this trust root into the game, so changing the key later needs a new build. Restart the editor after changing them. Use a key generation and signing tool approved by the publisher.
3. Select the Mod in the **SoloAS → FeatureMods** window and click **Assemble**. This creates a delivery folder under the project's `Saved/FeatureModPackages/` containing the Mod folder `<name>/`, the draft manifest `<name>.manifest.json` and the file to sign, `<name>.canonical`. Sign `.canonical` with an external Ed25519 tool and put the signature, in Base64, into `signature.value` in the manifest; do not change the Mod files afterwards. The manifest lists every file in the Mod folder with its SHA-256; it is a different file from `FeatureMod.json`.
4. When deploying, put `<name>/` from the delivery folder in the game root's `FeatureMods/<name>/` and put `<name>.manifest.json` beside it; `.canonical` is not deployed.
5. At startup the game checks the signature, the Key ID, the engine version, the file hashes and the complete file set; a Mod that passes is marked as an official external Mod, and an official Mod that does not match is rejected.

The version floor applies only to signed Mods: it is recorded automatically the first time verification succeeds, after which a rollback is rejected by default; no floor file has to be placed by hand.

The project can turn on the "official external Mods only" switch (off by default); once on, only official external Mods load.

Before deployment you can verify a Mod package offline. Replace the angle-bracketed values in the command below with the engine folder, the project file, the full path of the manifest in the delivery folder and the Base64 public key; on success the log shows `MODKIT_PATCH_VERIFY_OK`.

```powershell
& "<UE>/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" "<full path of Project.uproject>" -run=ModKitPatchVerify -Kind=package "-Manifest=<full path of the manifest>" "-PublicKey=<Base64 public key>" -unattended -nocrashreports -NoMessaging
```

Player external Mods can call available APIs, inherit base classes and override events by default; the default denylist restricts console commands, file reading, writing and deletion, launching external programs, opening URLs, exiting the game, changing object properties by name, editor APIs, `QuitGame` and `DeleteGameInSlot`. Interfaces marked `internal` are always denied. Authors can look up available functions in the `PublicApi.as` provided by the project.

The project maintainer can append denylist rules in `Config/DefaultEngine.ini`, for example:

```ini
[/Script/AngelscriptModKit.ModKitSettings]
+DeniedApiPatterns=*FVector::FVector*
+DeniedBaseClassPatterns=APawn
+DeniedOverridePatterns=*AActor::BeginPlay*
```

These fields restrict calls, inheritance and event overrides respectively. Project rules apply alongside the default denylist, and deny rules take precedence. Contact the project maintainer to adjust permissions.
