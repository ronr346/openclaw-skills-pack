# Research Types — Ready-Made Sub-Agent Prompts

Copy, adapt, and fill in the `[BRACKETS]` before spawning.

---

## 🔐 Security / Infrastructure Audit

**Estimated time:** 5–15 min | **Model:** sonnet

```
Security audit of [SYSTEM/PROJECT] for Ron.

CONTEXT:
- Target: [file path or description, e.g., /mnt/c/Users/ron/Desktop/agentic_trading_bot/]
- OS: WSL2 + Ubuntu 24, Windows 11
- Workspace: /home/ron/.openclaw/workspace/

TASK:
Audit [SYSTEM] for security vulnerabilities and risks. Cover:
1. Exposed secrets / credentials (API keys, tokens hardcoded in source)
2. Network exposure (open ports, unsecured endpoints)
3. Dependency vulnerabilities (outdated packages, known CVEs)
4. Auth/access control issues
5. Data handling risks (logs, storage, transmission)

SOURCES:
- Read all source files in [TARGET_DIR]
- Run: grep -r "api_key\|secret\|password\|token" [TARGET_DIR] --include="*.py" --include="*.env" --include="*.json"
- Check requirements.txt or package.json for outdated deps

OUTPUT:
Save to: /home/ron/.openclaw/workspace/security-audit-[project]-$(date +%Y-%m-%d).md

Structure:
## TL;DR
## Critical Issues (fix immediately)
## Medium Issues (fix this week)
## Low Issues (fix eventually)
## Action Items (prioritized)

When done: openclaw system event --text "Security audit done: [project] — results in workspace" --mode now
```

---

## 💰 Token / Cost Optimization

**Estimated time:** 3–8 min | **Model:** sonnet

```
Token usage and cost optimization research for Ron's OpenClaw setup.

CONTEXT:
- Workspace: /home/ron/.openclaw/workspace/
- Skills loaded: check /home/ron/.openclaw/workspace/skills/ and ~/.npm-global/lib/node_modules/openclaw/skills/
- Model: claude-sonnet-4-6 (default)

TASK:
Analyze token consumption and find optimization opportunities:
1. Read all SKILL.md files in workspace/skills/ — identify bloated ones (>200 lines)
2. Read AGENTS.md, SOUL.md, USER.md — estimate base context size
3. Look for redundancy (same info in multiple places)
4. Identify which skills are rarely used but always loaded
5. Suggest caching, lazy-loading, or trimming strategies

OUTPUT:
Save to: /home/ron/.openclaw/workspace/token-optimization-$(date +%Y-%m-%d).md

Structure:
## TL;DR (estimated savings)
## Current Context Budget Breakdown
## Biggest Wins (sorted by token savings)
## Quick Fixes (< 30 min each)
## Action Items

When done: openclaw system event --text "Token optimization research done" --mode now
```

---

## 📈 Trading Strategy Research

**Estimated time:** 5–20 min | **Model:** sonnet or opus

```
Trading strategy research: [STRATEGY/TOPIC] for Ron's trading bot.

CONTEXT:
- Bot location: /mnt/c/Users/ron/Desktop/agentic_trading_bot/
- Workspace: /home/ron/.openclaw/workspace/
- Bot is Python-based, likely uses [exchange API if known]
- Goal: [e.g., improve entry signals, reduce drawdown, understand X strategy]

TASK:
Research [STRATEGY/TOPIC] covering:
1. How the strategy/concept works (mechanism)
2. Historical performance data (if available via web search)
3. Key parameters and how to tune them
4. Risks and failure modes
5. How it could apply to Ron's existing bot

SOURCES:
- Web search: "[strategy name] backtesting results site:reddit.com OR site:quantconnect.com OR site:medium.com"
- Read relevant files in bot dir if applicable
- Check for existing implementations / libraries

OUTPUT:
Save to: /home/ron/.openclaw/workspace/trading-research-[topic]-$(date +%Y-%m-%d).md

Structure:
## TL;DR
## Strategy Mechanics
## Performance Data / Evidence
## Key Parameters
## Risks & Failure Modes
## How to Apply to Bot
## Action Items

When done: openclaw system event --text "Trading research done: [topic]" --mode now
```

---

## 🛠️ Technical / Architecture Research

**Estimated time:** 3–10 min | **Model:** sonnet

```
Technical research: [TOPIC/TECHNOLOGY] for Ron.

CONTEXT:
- OS: WSL2 + Ubuntu 24, Windows 11
- Stack: [relevant stack, e.g., Python, FastAPI, Node.js, etc.]
- Goal: [e.g., understand best practices, evaluate library X vs Y, design a system]

TASK:
Research [TOPIC] covering:
1. How it works / key concepts
2. Best practices (2024–2025)
3. Common pitfalls and anti-patterns
4. Relevant libraries / tools
5. Concrete examples applicable to Ron's setup

SOURCES:
- Web search: "[topic] best practices 2025"
- Web search: "[topic] common mistakes"
- Official docs: [URL if known]
- GitHub: search for reference implementations

OUTPUT:
Save to: /home/ron/.openclaw/workspace/tech-research-[topic]-$(date +%Y-%m-%d).md

Structure:
## TL;DR
## Core Concepts
## Best Practices
## Anti-Patterns to Avoid
## Recommended Tools / Libraries
## Examples
## Action Items

When done: openclaw system event --text "Tech research done: [topic]" --mode now
```

---

## 🌐 General Knowledge / Competitive Research

**Estimated time:** 3–10 min | **Model:** haiku (simple) / sonnet (complex)

```
Research: [TOPIC] for Ron.

TASK:
Investigate [TOPIC] and produce a thorough summary covering:
1. Overview / background
2. Key facts and findings
3. Pros / cons or opportunities / risks (if applicable)
4. Recent developments (2024–2025)
5. Bottom line / recommendation

SOURCES:
- Web search: "[topic]"
- Web search: "[topic] review 2025" or "[topic] vs alternatives"
- Read specific URLs if provided: [URLs]

OUTPUT:
Save to: /home/ron/.openclaw/workspace/research-[topic]-$(date +%Y-%m-%d).md

Structure:
## TL;DR
## Background
## Key Findings
## Pros & Cons / Opportunities & Risks
## Recent Developments
## Action Items

When done: openclaw system event --text "Research done: [topic]" --mode now
```

---

## 🔍 OpenClaw / Agent-Specific Research

**Estimated time:** 2–5 min | **Model:** haiku

```
Research OpenClaw [FEATURE/BEHAVIOR] for Ron.

CONTEXT:
- Workspace: /home/ron/.openclaw/workspace/
- OpenClaw installed: ~/.npm-global/lib/node_modules/openclaw/
- Skills: workspace/skills/ + ~/.npm-global/lib/node_modules/openclaw/skills/

TASK:
Investigate [FEATURE/BEHAVIOR]:
1. Read relevant SKILL.md files: [specific skills if known]
2. Read AGENTS.md and related docs
3. Run: openclaw --help or openclaw [subcommand] --help
4. Search source if needed: find ~/.npm-global/lib/node_modules/openclaw -name "*.js" | head -20

OUTPUT:
Save to: /home/ron/.openclaw/workspace/openclaw-research-[topic]-$(date +%Y-%m-%d).md

When done: openclaw system event --text "OpenClaw research done: [topic]" --mode now
```
