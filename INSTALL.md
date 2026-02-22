# Skills Installation Guide

## Step 1 — Copy Skills
Copy the entire `skills/` folder into your OpenClaw workspace:
```
~/.openclaw/workspace/skills/
```
On Windows: `C:\Users\<YOU>\.openclaw\workspace\skills\`

## Step 2 — Copy Knowledge Files (Optional)
Copy files from `knowledge/` into your workspace root:
```
~/.openclaw/workspace/
```

## Step 3 — Required API Keys
Add these to your environment or `~/.openclaw/.env`:

| Key | What for | Where to get it |
|-----|----------|-----------------|
| ANTHROPIC_API_KEY | Claude models (required) | console.anthropic.com |
| BRAVE_API_KEY | Web search | brave.com/search/api |
| GROQ_API_KEY | Voice transcription (Whisper) | console.groq.com |

## Step 4 — Required CLI Tools
Install these for full functionality:
- **Claude Code**: `npm install -g @anthropic-ai/claude-code` (for coding-agent skill)
- **GitHub CLI**: `winget install GitHub.cli` or https://cli.github.com (for github skill)

## Step 5 — Verify
Send your bot a message: "list your skills"
It should see all 12+ skills.

## Skill Highlights
- **research-agent**: Spawns background research sub-agents (uses Opus)
- **coding-agent**: Delegates coding to Claude Code in background
- **take-the-wheel**: Urgent execution mode — bot drives, you answer
- **qullamaggie-expert**: Kristjan Qullamaggie momentum trading methodology
- **gsd**: Full project planning and execution workflow
- **github**: GitHub CLI integration (issues, PRs, CI)
