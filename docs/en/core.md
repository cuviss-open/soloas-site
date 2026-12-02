# Plugin core

With no other features enabled, soloAS core behaves essentially like the UE-AS fork. See the [Hazelight documentation](https://angelscript.hazelight.se/).

## Key differences and improvements

- Scripting runs on stock UE as project plugins, without building the engine.
- If assets brought over from projects that use the UE-AS fork as their engine report an empty saved engine version, use **SoloAS → Resave assets with empty engine version** to resave them in bulk.
- Fixed a case where a script object's destructor could run twice during garbage collection or hot reload.
- A truncated or corrupted precompiled script cache is now rejected with a clear error instead of failing partway through loading.

## Technical limitations

- Close the editor before unloading or reloading soloAS plugin modules. Script hot reload and Live Coding remain available for everyday development.
- FullReload on stock UE can take longer than on the UE-AS fork; the difference depends on the project.
- Some editor experience improvements take full effect only on the stock engine version this release supports; runtime and packaged games are not affected.

[API differences between the latest soloAS and the UE-AS fork](api-differences.md)
