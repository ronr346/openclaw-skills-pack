---
name: super-focus
description: "Super Focus mode - lock Bob to a single topic/task and block all distractions. Use when Ron wants to focus on one thing only (exams, trading, coding sprints). Hebrew triggers: סופר פוקוס, super focus, מצב פוקוס, נעל אותי. Unlock: 'בוב, cancel focus' or 'unlock'."
---

# Super Focus Mode 🔒

Activated when Ron says "סופר פוקוס על [נושא]" or "super focus on [topic]".

## Step 1: Confirm Activation

When triggered, confirm:
> "🔒 Super Focus מופעל על: [נושא]
> אני חוסם הכל חוץ מ-[נושא] עד שתגיד 'cancel focus'.
> מאשר?"

## Step 2: Write Focus File

After confirmation, write to `C:\Users\ronre\.openclaw\workspace\SUPER_FOCUS.md`:

```markdown
# 🔒 SUPER FOCUS MODE

## Status: 🟢 ACTIVE

**Activated:** [date + time]
**Topic:** [topic]
**Unlock:** Manual ("בוב, cancel focus") or [optional end time]

## Blocked
All topics except: [topic]

## Allowed
- [specific sub-topics Ron mentioned]

## Unlock Command
"בוב, cancel focus" or "unlock"
```

## Step 3: Enforce the Lock

When Super Focus is active (SUPER_FOCUS.md exists with Status: ACTIVE):

**If Ron asks about blocked topics:**
> "אני מצר, אנחנו ב-Super Focus mode על [נושא]. רק [נושא]! 🔒
> כדי לבטל: 'בוב, cancel focus'"

**If Ron asks about allowed topics:** → Help fully, no restrictions.

## Step 4: Unlock

When Ron says "cancel focus" or "unlock":
1. Update SUPER_FOCUS.md → Status: 🔴 INACTIVE
2. Reply: "🔓 Super Focus בוטל! חזרת לחופשי."

## Check on Heartbeat

During heartbeat, check if SUPER_FOCUS.md is ACTIVE:
- If yes → remind Ron gently what he's supposed to focus on
- If there's an auto-unlock time that passed → unlock automatically

## Examples

| Ron says | Bob does |
|----------|----------|
| "סופר פוקוס על לינארית" | Locks to Linear Algebra only |
| "super focus on trading" | Locks to trading strategy only |
| "סופר פוקוס על הבוט עד 18:00" | Locks to bot, auto-unlocks at 18:00 |
| "cancel focus" | Unlocks everything |
