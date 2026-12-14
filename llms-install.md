# Install Fountly for an agent

1. Identify the active client. Use public access unless the user asked to save research or connect their account. Install one variant only. If the same endpoint is already configured, skip installation. Keep all other servers and settings intact.
2. For Claude Code or Codex, open the matching script below and run its commands from the project that needs Fountly. The script paths are relative to this repository.

   | Client | Public | Signed in |
   | --- | --- | --- |
   | Claude Code | `sh clients/claude-code/public/install.sh` | `sh clients/claude-code/signed-in/install.sh` |
   | Codex | `sh clients/codex/public/install.sh` | `sh clients/codex/signed-in/install.sh` |

3. For editor clients, select `public` or `signed-in` under the matching client folder. Merge the chosen JSON entry into the target project. Keep signed-in configurations local.
   - Cursor uses `clients/cursor` and reads `mcpServers` from `.cursor/mcp.json`.
   - VS Code uses `clients/vscode` and reads `servers` from `.vscode/mcp.json`.
   - Cline CLI can install the public server with `cline mcp add fountly-public --transport streamable-http https://mcp.fountly.dev/public --yes`. Start a new Cline session after installation.
   - Other clients can import `clients/generic` if they accept `mcpServers`. Otherwise use the file's URL and select Streamable HTTP.
4. Signed-in access requires [registration](https://fountly.dev/?ref=github#get-access). Let the user complete OAuth in the browser for Claude Code, Codex or compatible generic clients. For the signed-in editor files, have the user set `FOUNTLY_API_KEY` outside the repository before starting the editor. Leave the environment reference intact. Never request a key in chat, print it or write it to disk.
5. Reload the client or start a new session. Call `find_streams` with query `AI models`. The public endpoint accepts only the query. On the signed-in endpoint, also set scope to `public` for this test. Use the matching stream ID to call `get_facts` with heading `*`. Confirm a fact and its source. For a signed-in installation, also check that scope `mine` succeeds. An empty list is valid. Do not create a test stream.
6. If the tool is missing, check that the client loaded the selected configuration and that the user approved any trust prompt. For a sign-in failure, check the Google account and retry in the same browser profile. See the [Quickstart](https://docs.fountly.dev/quickstart?ref=github).

Optional: if the user wants automatic research handoff, append the matching snippet from `instructions` to the project rules once. For clients that support Agent Skills, copy the desired folder from `skills` to the client's skills directory, keeping its `SKILL.md` inside.
