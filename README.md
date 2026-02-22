# 🤖 OpenClaw Skills Starter Pack

A curated collection of useful skills for [OpenClaw](https://github.com/openclaw/openclaw) — the open-source autonomous AI agent framework.

Perfect for getting started with OpenClaw or extending your agent's capabilities.

---

## 📦 What's Included

| Skill | Description |
|-------|-------------|
| **coding-agent** | Delegate coding tasks to background AI agents |
| **gemini** | Gemini CLI for one-shot Q&A, summaries, and generation |
| **gh-issues** | Fetch GitHub issues, spawn agents to fix them, open PRs |
| **github** | Interact with GitHub using the `gh` CLI |
| **gsd** | Get Shit Done — full project planning and execution workflow |
| **healthcheck** | Host security hardening and risk-tolerance configuration |
| **qmd** | Search and retrieve markdown documents from local knowledge bases |
| **research-agent** | Spawn background research sub-agents for deep investigation |
| **skill-creator** | Create or update OpenClaw skills |
| **take-the-wheel** | Urgent execution mode — agent takes the lead and drives to completion |
| **weather** | Get current weather and forecasts |

Plus **trading knowledge files** for Qullamaggie momentum strategies.

---

## 🚀 Installation

1. Make sure [OpenClaw](https://github.com/openclaw/openclaw) is installed:
   ```bash
   npm install -g openclaw
   ```

2. Copy the skills to your OpenClaw workspace:
   ```bash
   cp -r skills/* ~/.openclaw/workspace/skills/
   ```

3. Restart OpenClaw and the skills will be auto-detected.

---

## 📖 Usage

Each skill has its own `SKILL.md` with detailed instructions. OpenClaw automatically matches user requests to the right skill based on the description.

---

## 🤝 Contributing

Found a useful skill? Submit a PR! Each skill should have:
- `SKILL.md` — Instructions for the agent
- Any supporting scripts or templates

---

## 📄 License

MIT — Use freely, contribute back.

---

Built with ❤️ for the OpenClaw community.
