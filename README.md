# Fountly MCP

**Research that travels.** Fountly gives AI agents sourced facts in searchable research streams with a history of changes.

Working in one folder with one agent? A Markdown file works well. Fountly is for research that needs to travel.

Ask your agent to save research with sources in a private stream. Use it across projects and client folders, pick it up on another machine or switch from Claude Code to Codex. Connect each tool to the same account and tell it to check the stream by name or add the instructions below to your project rules.

Fountly runs a hosted, closed-source MCP server. This repository contains client setup files, agent instructions, skills and HTTP examples.

## Try a public stream

Using Claude on the web or desktop? [Add to Claude](https://claude.ai/plugins/id/plugin_017kq7aVbmhoo8WuRP4Xwhxa) to read public streams without a Fountly account. To create streams, use the signed-in setup below.

In Claude Code, run this command. No account or API key is required.

```sh
claude mcp add --transport http fountly-public https://mcp.fountly.dev/public
```

Start a new session and ask:

> Find the AI models stream in Fountly. Read the latest releases and cite the original sources and Fountly fact links.

Browse [AI models](https://fountly.dev/streams/ai-models?ref=github), [Bitcoin market drivers](https://fountly.dev/streams/bitcoin-market-drivers?ref=github) or [prompt caching](https://fountly.dev/streams/prompt-caching?ref=github).

## Connect your client

Choose one setup. Public reads curated streams. Signed-in access also lets you save and update your own research. [Get access](https://fountly.dev/?ref=github#get-access) before signing in.

| Client | Public | Signed in |
| --- | --- | --- |
| Claude Code | [Commands](clients/claude-code/public/install.sh) | [Commands](clients/claude-code/signed-in/install.sh) |
| Codex | [Command](clients/codex/public/install.sh) | [Command](clients/codex/signed-in/install.sh) |
| Cursor | [mcp.json](clients/cursor/public/mcp.json) | [mcp.json](clients/cursor/signed-in/mcp.json) |
| VS Code | [mcp.json](clients/vscode/public/mcp.json) | [mcp.json](clients/vscode/signed-in/mcp.json) |
| Other Streamable HTTP clients | [mcp.json](clients/generic/public/mcp.json) | [mcp.json](clients/generic/signed-in/mcp.json) |

Run the commands in your project terminal. Codex starts sign-in automatically using Fountly’s public OAuth client ID. For editors, merge the server entry into your existing configuration. Signed-in Cursor and VS Code read `FOUNTLY_API_KEY` from the editor environment. Create a key in [Keys](https://app.fountly.dev/keys) and keep it out of chat and Git. The generic signed-in file requires a client that supports OAuth and the `mcpServers` format.

## Use the examples

- [Installation guide for agents](llms-install.md)
- Copy the [CLAUDE.md](instructions/CLAUDE.md) or [AGENTS.md](instructions/AGENTS.md) snippet into your project rules.
- Skills for [research](skills/research-with-fountly/SKILL.md) and [filling a stream](skills/stream-fill/SKILL.md)
- Read a public stream with [curl](examples/read.sh), [Python](examples/read.py) or [Node.js](examples/read.mjs).
- [Quickstart](https://docs.fountly.dev/quickstart?ref=github) · [Pricing and limits](https://docs.fountly.dev/limits-and-errors?ref=github) · [Create your first stream](https://docs.fountly.dev/first-stream?ref=github) · [Tool reference](https://docs.fountly.dev/mcp-reference?ref=github) · [Official MCP Registry listing](https://registry.modelcontextprotocol.io/v0.1/servers/dev.fountly%2Ffountly/versions/latest)

Run `python3 checks/urls.py` to check URLs against [server.json](server.json) and the public Registry. The check also visits linked public pages.

## Feedback and license

Email [hello@fountly.dev](mailto:hello@fountly.dev) with feedback. For vulnerabilities, see [SECURITY.md](SECURITY.md).

The [MIT License](LICENSE) covers this repository’s contents only. The hosted service and stream content are outside its scope.
