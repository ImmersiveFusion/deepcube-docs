---
title: MCP Server (retired)
description: The DeepCube MCP Server, an open-source Model Context Protocol server for querying DeepCube telemetry from an AI agent, is retired and no longer works with the current DeepCube platform.
diataxis: reference
tags: [reference, mcp, integration, retired]
---

# MCP Server (retired)

!!! warning "Retired"
    The DeepCube MCP Server is retired. It no longer works with the current DeepCube platform, so it cannot sign in or return your telemetry. Do not install it for new work.

The [DeepCube MCP Server](https://github.com/ImmersiveFusion/deepcube-mcp-server){ target="_blank" } was an open-source [Model Context Protocol](https://modelcontextprotocol.io){ target="_blank" } server that let an AI agent, such as GitHub Copilot in VS Code, query a grid's traces, logs and diagnostics.

| Item | Detail |
|---|---|
| **Status** | Retired |
| **Last release** | 0.2.1 |
| **Why** | It calls an API host that DeepCube no longer serves |
| **Source** | Kept on GitHub for reference, under the MIT license |

If you set it up before, remove it from your MCP client: in VS Code, delete its entry from your `mcp.json`; in Claude Code, run `claude mcp remove <name>` with the name you registered it under. To work with your telemetry today, use [DeepCube Web](../../../DC/Web/index.md) or the [Platform API](../../API/index.md).
