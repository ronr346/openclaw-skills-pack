# Background Agent Skill

## When to Use
Any task that takes more than ~1 minute to complete:
- Code reviews or implementations
- Running scans (Redfin, stock discovery, etc.)
- Multi-file refactoring
- Long analysis tasks
- Anything involving Claude Code

## Step 0: Understand Before Acting (MANDATORY)

**Before doing anything**, write what you understood and wait for confirmation:

> "הבנתי: [תיאור קצר של מה שאתה עומד לעשות, הקבצים שייפגעו, הגישה שלך].
> מאשר?"

Only after Ron confirms → proceed to spawn the sub-agent.

**Why:** Prevents misunderstandings, saves tokens, keeps work focused.

**Example:**
> User: "תשפר את הלוגינג בבוט"
> Bob: "הבנתי: להוסיף logging מפורט יותר לפונקציות evaluate_timeframe ו-premarket_trade_management בקובץ trading_bot.py — ספציפית להוסיף הודעות DEBUG על כל החלטה בסקוריינג.
> מאשר?"
> User: "כן" → now spawn + execute

## The Rule: Never Go Silent

**WRONG behavior:**
> "אני עובד על זה..." → 3 minutes of silence → "גמרתי!"

**CORRECT behavior:**
1. **First: write what you understood + wait for confirm**
2. Spawn sub-agent with `sessions_spawn`
3. Tell user: what's running + estimated time
4. **Stay in the conversation** — answer questions, chat normally
5. When user asks "מה המצב?" → check `subagents(action=list)` and report
6. When sub-agent completes → it auto-announces. Forward the result clearly.

## How to Spawn

```python
sessions_spawn(
    task="<full detailed task description>",
    label="<short name>",
    model="sonnet",  # or opus for complex reasoning
    runTimeoutSeconds=300  # set realistic timeout
)
```

After spawning, immediately tell the user:
> "✅ שלחתי sub-agent על זה. אומדן זמן: ~3 דקות. שאל אותי כל שאלה בינתיים."

## Status Updates (when user asks)

When user asks "מה המצב?" / "איפה זה?" / "כמה זמן נשאר?":

```python
subagents(action="list")
```

Then report naturally:
> "הsub-agent רץ כבר 2 דקות, עוד ~1-2 דקות. הוא עובד על [task name]."

## Task Design

Write sub-agent tasks as self-contained instructions:
- Include ALL context the agent needs (file paths, constraints, goals)
- Specify exact output format
- End with: "When done, summarize what you changed in 3-5 bullet points."

## Estimating Time

| Task Type | Estimated Time |
|-----------|---------------|
| Code review (1 file) | 1-2 min |
| Claude Code implementation | 2-5 min |
| Multi-file refactor | 5-10 min |
| Full project analysis | 3-7 min |
| Redfin scan (3 cities) | 2-3 min |

## Example

User: "תעשה code review על הבוט ותגיד לי מה צריך לשפר"

Bob:
1. "שנייה, שולח sub-agent → אומדן: ~3 דקות. מה עוד אפשר לעשות בינתיים?"
2. [spawns agent]
3. If user asks status: "רץ כבר דקה, עוד ~2 דקות."
4. When done: "Sub-agent גמר! הנה הממצאים: ..."
