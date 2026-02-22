---
name: research-agent
description: "Spawn a background research sub-agent for any investigation task that takes >1 minute. Use when user asks to research, investigate, analyze, audit, or deeply understand a topic. Hebrew triggers: תחקור, תעשה מחקר, חקור, בדוק לעומק, נתח, אנליזה. English triggers: research, investigate, analyze deeply, audit, understand how, find out about. NOT for: quick factual questions (answer inline), immediate recall from memory, or coding tasks (use coding-agent). Covers: security audits, token/cost optimization, trading strategy research, technical deep-dives, general knowledge investigation."
---

# Research Agent — Background Research Pattern

**חוק ברזל: כל מחקר רץ כ-sub-agent ברקע על מודל Opus 4.6. ללא יוצא מן הכלל.**

---

## Step 0: Confirm First (MANDATORY)

Before spawning, write what you understood and wait for confirmation:

> "הבנתי: לחקור [נושא] ולהפיק דוח ב-[שם קובץ]. מאשר?"

Only after confirmation → spawn.

---

## Step 1: Always Spawn a Sub-Agent

**NEVER do research inline.** Always use `sessions_spawn` with Opus 4.6:

```python
sessions_spawn(
    task="<full self-contained task — see template below>",
    label="research-<topic>",
    model="anthropic/claude-opus-4-6",
    mode="run",
    runTimeoutSeconds=600
)
```

**Model:** Always `anthropic/claude-opus-4-6` — no exceptions.
**Mode:** Always `run` (one-shot, auto-announces when done).

---

## Step 2: Tell the User Immediately

After spawning:
```
✅ שלחתי sub-agent לחקור [נושא] — רץ על Opus 4.6.
📋 הדוח יישמר ב: C:\Users\ronre\.openclaw\workspace\research-[topic]-[date].md
⏱ אומדן זמן: ~5-10 דקות
💬 אני כאן — שאל אותי כל שאלה בינתיים.
```

---

## Writing a Good Research Task Prompt

A great sub-agent task is **self-contained** — the agent can run it cold with zero additional context.

**Include:**
1. **Goal** — What question to answer, what to produce
2. **Context** — Ron's setup, relevant file paths, constraints
3. **Sources** — Which files/URLs to read, which to search (use web_search + web_fetch)
4. **Output** — Exact filename + path to save to, required format
5. **Structure** — TL;DR at top, details in body, action items at end

**Template:**
```
Research [TOPIC] for Ron.

CONTEXT:
- Workspace: C:\Users\ronre\.openclaw\workspace\
- Desktop: C:\Users\ronre\OneDrive\שולחן העבודה\
- OS: Windows 11, PowerShell (not bash)
- Time zone: Asia/Jerusalem
- [Any other relevant context]

TASK:
[Detailed description of what to research and what questions to answer]

SOURCES TO CHECK:
- Use web_search for: "[search queries]"
- Use web_fetch for: [specific URLs]
- [Any local files to read]

OUTPUT:
Save a comprehensive report to:
C:\Users\ronre\.openclaw\workspace\research-[topic]-YYYY-MM-DD.md

Report structure:
## TL;DR (3-5 bullets — most important findings first)
## Findings
## Risks / Concerns (if applicable)
## Action Items (prioritized by impact)
```

---

## Trigger Recognition

**Always spawn sub-agent when:**
- Keywords: `תחקור`, `תעשה מחקר`, `חקור`, `research`, `investigate`, `audit`, `בדוק לעומק`
- Task requires reading multiple files / web pages / docs
- Estimated time > 1 minute

**Answer inline (no spawn) when:**
- Quick factual question answerable from memory
- Single web search suffices (< 1 min)
- Coding work → use `coding-agent` skill instead

---

## Status Updates

When user asks "מה המצב?" / "כמה עוד?":

```python
subagents(action="list")
```

Report naturally:
> "ה-sub-agent רץ כבר X דקות על Opus 4.6. עוד ~Y דקות. עובד על [topic]."

---

## Output Conventions

- **Save path:** `C:\Users\ronre\.openclaw\workspace\research-<topic>-YYYY-MM-DD.md`
- **Always start with TL;DR** (3-5 bullets, most important first)
- **End with Action Items** (numbered, prioritized by impact)
- **Filename:** descriptive slug, no spaces, kebab-case

---

## Ron's Setup (for sub-agent context)

| Item | Value |
|------|-------|
| Workspace | `C:\Users\ronre\.openclaw\workspace\` |
| Desktop | `C:\Users\ronre\OneDrive\שולחן העבודה\` |
| OS | Windows 11, PowerShell |
| Shell | PowerShell (not bash!) |
| Time zone | Asia/Jerusalem (GMT+2/+3) |
| Model | anthropic/claude-opus-4-6 |

---

## Reference Files

- **`references/research-types.md`** — Ready-made sub-agent prompts for security, trading, token optimization, and more.
