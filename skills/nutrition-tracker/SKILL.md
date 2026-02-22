---
name: nutrition-tracker
description: Personal calorie and macro tracker for Ron. Use when Ron logs food he ate, asks how many calories he consumed, wants a daily or weekly nutrition summary, asks about remaining macros/calories, wants to check his protein intake, or anything related to food tracking, diet progress, or cutting phase nutrition. Replaces MyFitnessPal. Ron's targets: 3050 cal, 200g protein, 383g carbs, 80g fat per day.
---

# Nutrition Tracker

Ron's personal macro tracker. Targets: **3050 cal | 200g protein | 383g carbs | 80g fat** (cutting phase, 115→95kg goal).

## Script Location

```
skills/nutrition-tracker/scripts/log.py
```

## Commands

### Log food
```bash
python3 skills/nutrition-tracker/scripts/log.py log "150g חזה עוף מבושל, 200g אורז לבן מבושל, 2 ביצה שלמה"
```
- Separate multiple items with commas
- Accepts Hebrew or English food names
- Format: `[amount][unit] [food name]` — e.g. `150g chicken breast`, `2 eggs`, `1 scoop protein shake`

### Daily summary
```bash
python3 skills/nutrition-tracker/scripts/log.py summary
```

### Weekly summary
```bash
python3 skills/nutrition-tracker/scripts/log.py summary --week
```

### Clear today's log
```bash
python3 skills/nutrition-tracker/scripts/log.py clear
```

### View/update targets
```bash
python3 skills/nutrition-tracker/scripts/log.py targets
python3 skills/nutrition-tracker/scripts/log.py targets --calories 3050 --protein 200
```

## Food Database

Reference: `references/foods.json` — includes common Israeli and international foods.

If a food is not found, use `web_search` to find its macros per 100g and either:
1. Add it to `references/foods.json` for future use
2. Calculate manually and log with a known similar food as approximation

## Workflow

When Ron says he ate something (voice or text):
1. Run `log.py log "..."` with the items parsed from his message
2. Show the output (what was logged + daily progress bar)
3. If protein is low (< 150g by evening), remind him to hit his protein target
4. If calories are near limit, warn before he eats more

When Ron asks "how am I doing today" or "כמה אכלתי":
1. Run `log.py summary`
2. Report totals conversationally

## Data Storage

Logs saved to: `~/.openclaw/workspace/data/nutrition_log.json`
Targets saved to: `~/.openclaw/workspace/data/nutrition_targets.json`
