# AI-assisted development

## Humans: view and write in VS Code

- Install: search for “soloAS” in the VS Code Extensions view, or install it from the [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=cuviss.soloas) or [Open VSX](https://open-vsx.org/extension/cuviss/soloas).
- Open the project: enable **SoloAS Developer Tools**, then choose **SoloAS → Open in VS Code** in the editor.
- The extension provides completion, signature help, F12 navigation, diagnostics and debugging, and compile errors after a save return to the Problems panel; the **Angelscript API** sidebar lets you search, list and view API details. The soloAS extension fully covers the original Hazelight extension’s features. If the original extension is also installed, soloAS will prompt you once to disable it; having both enabled causes duplicate diagnostics.
- Debugging: while the editor is running, VS Code connects to the debug service so you can set breakpoints, step through code and inspect variables. Breakpoints also work inside lambda callbacks.
- The extension gets types and compile information from the editor's AS DebugServer, on port `27099` by default, and connects by itself. If you changed the port, make `SoloAS.unrealConnectionPort` match the Connection Port in the project's Angelscript settings.
- When the editor is not running, or was started with `-NoMessaging` or `-NoASDebugServer`, the live features are unavailable.

## AI: assist development through MCP

**SoloASMcpHost** ships with SoloASDeveloperTools in `Binaries/ThirdParty/SoloASMcpHost/Win64/`, already built; it runs directly, needs no .NET installed and needs no building. The AI tool starts the Host over stdio, and it connects to the local editor at `127.0.0.1:27099`.

In the editor choose **SoloAS → AI-assisted development → Copy MCP configuration**; it generates a configuration with the Host, the engine directory, the `.uproject` path and the port already filled in, ready to paste into the AI tool.

Claude Code adds it with the command below; for other AI tools, configure the same command and arguments as a local stdio MCP, or merge them into the project root's `.mcp.json` (the editor menu has already filled in the values in angle brackets):

```text
claude mcp add --transport stdio --scope project soloas-angelscript -- "<SoloASDeveloperTools>/Binaries/ThirdParty/SoloASMcpHost/Win64/SoloASMcpHost.exe" --engine "<UERoot>" --project "<Project.uproject>" --lane stock --debug-host 127.0.0.1 --debug-port 27099
```

```json
{
  "mcpServers": {
    "soloas-angelscript": {
      "type": "stdio",
      "command": "<SoloASDeveloperTools>/Binaries/ThirdParty/SoloASMcpHost/Win64/SoloASMcpHost.exe",
      "args": [
        "--engine", "<UERoot>",
        "--project", "<Project.uproject>",
        "--lane", "stock",
        "--debug-host", "127.0.0.1",
        "--debug-port", "27099"
      ]
    }
  }
}
```

- **Online and offline**: The available APIs come from the running editor’s type table, including registered native bindings and compiled script types. Connect to the editor once before your first API query. After that, you can query the last saved type information while the editor is closed. If no snapshot is available, the query returns `DebugServer runtime type table is not available yet`; reconnect to the editor and query again.
- **Using it with UE's official MCP**: the soloAS Host covers AS APIs, script types, diagnostics and debugging; UE's `ModelContextProtocol` covers assets, scenes and other operations in the editor. Their ports and protocols have nothing to do with `27099`, and neither depends on the other.

## Copy this to the AI so it helps configure

In an AI coding tool that can reach your local UE project, run commands and edit files, copy the paragraph below and then tell it what you want to build:

> Help me configure this local project using the installed soloAS plugin documentation and the website's AI-assisted development page. First find UE, the `.uproject`, Developer Tools and AutoBind. Connect SoloASMcpHost to this AI tool's MCP client and confirm that it reaches this project's editor.
>
> For the feature I want to build, check the available APIs and configure the AutoBind selection, `FeatureMod.json` dependencies and any player external Mod deny rules needed in `ModKitSettings`. Use SoloAS menus where possible. If no form is available, edit the project configuration while keeping existing content. Refresh bindings when needed and explain the native compilation and restart steps.
>
> Distinguish offline snapshots from live editor results, and verify that the Mod is allowed to call the selected APIs. Ask for missing paths or requirements only when needed to complete the setup. Finish with the configuration diff and actual verification results.

Where the AI writes configuration:
- AutoBind selection: `Config/DefaultAngelscriptAutoBind.ini`
- The Mod's own configuration: `<Mod root>/FeatureMod.json`
- Player external Mod API restrictions: `[/Script/AngelscriptModKit.ModKitSettings]` in `Config/DefaultEngine.ini`

After new native bindings are generated, compile natively and restart the editor.

## What MCP provides

- **API queries, read only**: Ask the AI to search the project's available types, functions and properties, inspect signatures, sources and symbol metadata, browse by module or type, and compare catalog changes. Searches start with core APIs; widen the search to all APIs if needed. These queries do not modify the project.
- **Script types and project information, read only**: list the script types the editor has compiled, read the project, plugins, script roots and connection state, and read the compile diagnostics the editor pushes.
- **Batch script edits**: The AI can call `as_edit_begin` to pause automatic compilation, save all files, then call `as_edit_end` and check the result. The pause lasts 120 seconds by default and can be extended to 600 seconds. A timeout or disconnection resumes compilation, including scripts you saved manually while paused. Resume earlier from **SoloAS → AI-assisted development**, or request a compile with `as_compile`.
- **Project packaging tools**: use Developer Tools to read settings, precheck and run packaging, and, according to tool permissions, save packaging settings or request job cancellation.
- **Debugging**: read the call stack and variables while paused; set and clear breakpoints, continue and step, and evaluate expressions. These change breakpoints or execution state, and evaluation may have side effects, so it is not read only.

Finding an API does not mean a Mod is allowed to call it; player external Mod calls are subject to the project's API restrictions.
