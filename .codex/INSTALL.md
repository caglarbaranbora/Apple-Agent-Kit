# Installing Apple Agent Kit for Codex

Enable Apple Agent Kit's Skills in Codex via native skill discovery, or via Codex's
plugin marketplace. Both paths load the same `skills/` directory Claude Code uses —
there is no separate Codex build of this content.

## Option A: Plugin marketplace

Inside a Codex CLI session:

```
/plugin marketplace add caglarbaranbora/Apple-Agent-Kit
```

Then install the `apple-agent-kit` plugin from that marketplace and restart Codex.
To update later, run this in a shell; it refreshes the marketplace and the installed plugin:

```bash
codex plugin marketplace upgrade apple-agent-kit-marketplace
```

## Option B: Manual clone + symlink

### Prerequisites

- Git

### Installation

1. **Clone this repository:**
   ```bash
   git clone https://github.com/caglarbaranbora/Apple-Agent-Kit.git ~/.codex/apple-agent-kit
   ```

2. **Link the whole clone** (not only its `skills/` directory, because Skills read
   `knowledge/` next to it):
   ```bash
   mkdir -p ~/.agents/skills
   ln -s ~/.codex/apple-agent-kit ~/.agents/skills/apple-agent-kit
   ```

   **Windows (PowerShell):**
   ```powershell
   New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.agents\skills"
   cmd /c mklink /J "$env:USERPROFILE\.agents\skills\apple-agent-kit" "$env:USERPROFILE\.codex\apple-agent-kit"
   ```

3. **Restart Codex** (quit and relaunch the CLI) to discover the skills.

### Verify

```bash
ls -la ~/.agents/skills/apple-agent-kit
```

**Windows (PowerShell):**
```powershell
Get-Item "$env:USERPROFILE\.agents\skills\apple-agent-kit"
```

You should see a symlink (or junction on Windows) pointing at your clone. If it points at
the clone's `skills/` directory, it follows an older version of these instructions: remove
it and run step 2 again, or Codex may not find the Knowledge Contracts.

### Updating

```bash
cd ~/.codex/apple-agent-kit && git pull
```

Skills update instantly through the symlink.

### Uninstalling

```bash
rm ~/.agents/skills/apple-agent-kit
```

Optionally delete the clone: `rm -rf ~/.codex/apple-agent-kit`.

**Windows (PowerShell):**
```powershell
Remove-Item "$env:USERPROFILE\.agents\skills\apple-agent-kit"
```

Do not add `-Recurse` — this must remove only the junction itself, not follow into the
linked directory. Optionally delete the clone:
`Remove-Item -Recurse "$env:USERPROFILE\.codex\apple-agent-kit"`.
