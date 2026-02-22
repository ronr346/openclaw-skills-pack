---
name: claude-code-expert
description: Expert guide for using Claude Code CLI for any coding task on Windows/PowerShell. AUTO-TRIGGER when user asks to: build, fix, refactor, implement, create code, run claude code, open terminal for coding, edit files, or any development task. Also triggers for: git worktrees, multi-agent workflows, visible terminal sessions, running agents in background.
---

# Claude Code Expert Skill

> **עודכן:** פברואר 2026 | מקורות: everything-claude-code (42K stars, Anthropic Hackathon Winner)

## When To Use This Skill
- כל משימת קידוד — build, fix, refactor, implement
- פתיחת Claude Code בטרמינל נראה (Ron רוצה לראות את העבודה!)
- הגדרת Claude Code לפרויקט חדש
- הרצת כמה agents במקביל עם git worktrees
- יצירת/שיפור CLAUDE.md
- הגדרת memory persistence ו-instincts
- התקנת MCPs ו-rules

## ⚠️ חוק ראשון — תמיד טרמינל נראה!
Ron רוצה לראות כל עבודה. תמיד פתח חלון PowerShell נראה:
```powershell
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd 'C:\path\to\project'; `$env:PYTHONUTF8='1'; claude --dangerously-skip-permissions 'your task'" -WindowStyle Normal
```
**לעולם לא** לעבוד שקט ברקע בלי לפתוח חלון נראה למשתמש.

---

## Quick Setup Checklist (פרויקט חדש)

1. ✅ `CLAUDE.md` בשורש הפרויקט (ראה template למטה, <100 שורות)
2. ✅ `.claude/commands/` עם: catchup.md, test.md, commit.md, plan.md
3. ✅ `.claude/rules/` עם Python/TypeScript rules
4. ✅ התקן everything-claude-code plugin (ראה למטה)
5. ✅ התקן MCPs חיוניים
6. ✅ הגדר Memory Persistence hooks

---

## CLAUDE.md Template (Game Changer!)

**זה הקובץ החשוב ביותר.** בלעדיו Claude מתחיל כל session מאפס.

```markdown
# [Project Name] — CLAUDE.md

## What This Is
[1-2 משפטים: מה הפרויקט עושה ומה ה-stack]

## Entry Point
[פקודה לריצה]

## Key Files
| File | Purpose |
|------|---------|
| main.py | נקודת כניסה |
| scanner.py | לוגיקת סריקה |
| config.py | הגדרות — אל תשנה ידנית |

## Architecture
[תיאור קצר של המבנה]

## Critical Rules ⚠️
- [מה אסור לשנות]
- [style guide]
- [כלל קריטי לפרויקט]

## Common Issues & Solutions
- [בעיה ידועה]: [פתרון]

## After Every Edit
[פקודת verification — pytest / לוג ריצה]
```

---

## everything-claude-code Plugin — התקנה

```bash
# בתוך Claude Code
/plugin marketplace add affaan-m/everything-claude-code
/plugin install everything-claude-code@everything-claude-code
```

**לאחר התקנה — התקן Rules ידנית (Windows PowerShell):**
```powershell
git clone https://github.com/affaan-m/everything-claude-code.git
cd everything-claude-code
# העתק Python rules
Copy-Item -Recurse rules/common/* ~/.claude/rules/
Copy-Item -Recurse rules/python/* ~/.claude/rules/
```

**מה מקבלים:** 13 agents + 43 skills + 31 commands מוכנים לשימוש.

---

## Memory Persistence — Context בין Sessions

### Instinct System (Continuous Learning)
אחרי כל session משמעותית, מחלץ patterns:
```bash
/instinct-extract
```
Claude שומר ל-`.claude/instincts/` — session הבאה טוענת אוטומטית.

### /catchup Command
צור קובץ `.claude/commands/catchup.md`:
```markdown
Read git log --oneline -20 and any .md files in .claude/memory/.
Summarize: what was built, current state, what's next.
```
כל session חדשה מתחיל עם `/catchup` — Claude מיד בסינק.

---

## Multi-Agent Parallel Workflows

### PM2 Commands (v1.4.0+)
```bash
/multi-plan "הוסף feature X לבוט"   # Claude מחלק לtasks
/multi-execute                        # מריץ במקביל
/multi-backend                        # agent ל-backend בלבד
/multi-frontend                       # agent ל-frontend בלבד
/multi-workflow                       # workflow מלא
/pm2                                  # ניהול processes
```

### Git Worktrees — הדרך הנכונה ל-Parallel
```powershell
git worktree add ..\bot-feature-a feature/a
git worktree add ..\bot-feature-b feature/b

# Terminal 1
cd ..\bot-feature-a; claude --dangerously-skip-permissions

# Terminal 2
cd ..\bot-feature-b; claude --dangerously-skip-permissions
```
כל agent על branch נפרד = אין קונפליקטים.

---

## Git Worktrees — עבודה מקבילית

מאפשר שני agents לעבוד על branches שונים **בו-זמנית** ללא קונפליקטים:

```powershell
# יצירת worktrees נפרדים
git worktree add ..\bot-feature-a feature/a
git worktree add ..\bot-feature-b feature/b

# פתיחת שני חלונות נראים במקביל
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '..\bot-feature-a'; claude --dangerously-skip-permissions" -WindowStyle Normal
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '..\bot-feature-b'; claude --dangerously-skip-permissions" -WindowStyle Normal

# ניקוי אחרי סיום
git worktree remove ..\bot-feature-a
git worktree remove ..\bot-feature-b
```

**מתי להשתמש:** refactor גדול, PR review, feature מקביל לproduction branch.

## Running Claude Code (Windows PowerShell)

```powershell
# Session פיתוח רגיל
claude --dangerously-skip-permissions

# עם מודל ספציפי
claude --model anthropic/claude-opus-4-6 --dangerously-skip-permissions

# Headless (לאוטומציה)
claude -p "your task here"

# המשך session אחרונה
claude --continue

# על תיקייה ספציפית
claude --dir C:\path\to\project --dangerously-skip-permissions
```

---

## Essential MCPs

```bash
# GitHub — PRs, issues, branches
claude mcp add @modelcontextprotocol/server-github

# תיעוד עדכני של libraries
claude mcp add @context7/mcp-server

# Browser automation
claude mcp add @executeautomation/playwright-mcp-server
```

---

## Power Workflows

### Plan First, Always
```
"תן לי תוכנית. אל תכתוב קוד עדיין."
→ לאחר אישור: "מעולה. התחל עם צעד 1."
```

### Verification Loops
```
Task 1 → /test ✅ → Task 2 → /test ✅ → Task 3
```
אם test נכשל → Claude עוצר ומתקן לפני שממשיך.

### Long Task Pattern
1. עבוד עד ~60% context
2. "תעד התקדמות ב-`.claude/memory/progress.md`"
3. `/clear`
4. Session חדשה: "קרא `.claude/memory/progress.md` והמשך"

### Token Management
- `/clear` בין tasks לא קשורים
- `/compact` ב-75% context: "סכם רק החלטות ושינויי קבצים"
- CLAUDE.md תחת 100 שורות
- `--print` mode לאוטומציה (ללא UI)

---

## Slash Commands לכל פרויקט

צור ב-`.claude/commands/`:

**catchup.md:**
```markdown
Read git log --oneline -20 and .claude/memory/*.md.
Summarize current state, what was built, what's next.
```

**test.md:**
```markdown
Run: python -m pytest tests/ -v
Report: passed/failed, any errors.
```

**commit.md:**
```markdown
Read git diff --staged.
Write a clear commit message.
Run git commit with the message.
Ask if to push.
```

**plan.md:**
```markdown
Before writing any code, create a step-by-step plan.
Include: files to change, risks, verification steps.
Wait for approval before executing.
```

---

## Model Selection Guide

| Task | Model | סיבה |
|------|-------|------|
| ארכיטקטורה + security | Opus 4.6 | reasoning עמוק |
| פיתוח רגיל | Sonnet 4.6 | מאוזן, מהיר |
| batch / אוטומציה | Sonnet 4.5 | מהיר, זול |
| CI/CD scripts פשוטים | Haiku | הכי זול |
| מחקר מקיף | Opus 4.6 | **תמיד** |

---

## Anti-Patterns ❌

- ❌ "תבנה לי X" → תמיד plan קודם
- ❌ הדבקת קבצים שלמים → תייחס לפי path
- ❌ session ארוכה לנושאים שונים → `/clear` בין נושאים
- ❌ Opus לbatch/אוטומציה → timeout, השתמש ב-Sonnet
- ❌ CLAUDE.md ארוך → כל שורה עולה טוקנים בכל session
- ❌ בלי `/catchup` בתחילת session → Claude לא יודע מה עשית
- ❌ בלי Instinct extraction → אף פעם לא לומד מטעויות

---

## Rules לפי שפה (Python)

התקן פעם אחת, עובד לתמיד:
```powershell
Copy-Item -Recurse everything-claude-code/rules/python/* ~/.claude/rules/
```

**מה כולל:**
- type hints חובה
- docstrings לכל פונקציה ציבורית
- error handling pattern אחיד
- test naming conventions
- import ordering
