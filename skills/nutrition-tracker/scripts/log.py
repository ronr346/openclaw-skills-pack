#!/usr/bin/env python3
"""
Nutrition Tracker - Log food and track macros
Usage:
  python3 log.py log "150g chicken breast, 200g rice, 2 eggs"
  python3 log.py summary
  python3 log.py summary --week
  python3 log.py clear
  python3 log.py targets
"""

import json
import sys
import os
from datetime import datetime, date, timedelta
from pathlib import Path

# Paths
SKILL_DIR = Path(__file__).parent.parent
FOODS_DB = SKILL_DIR / "references" / "foods.json"
DATA_FILE = Path.home() / ".openclaw" / "workspace" / "data" / "nutrition_log.json"
TARGETS_FILE = Path.home() / ".openclaw" / "workspace" / "data" / "nutrition_targets.json"

# Ron's defaults (can be overridden)
DEFAULT_TARGETS = {
    "calories": 3050,
    "protein": 200,
    "carbs": 383,
    "fat": 80
}

def load_db():
    with open(FOODS_DB) as f:
        return json.load(f)["foods"]

def load_log():
    if DATA_FILE.exists():
        with open(DATA_FILE) as f:
            return json.load(f)
    return {}

def save_log(log):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(log, f, indent=2, ensure_ascii=False)

def load_targets():
    if TARGETS_FILE.exists():
        with open(TARGETS_FILE) as f:
            return json.load(f)
    return DEFAULT_TARGETS

def save_targets(targets):
    TARGETS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(TARGETS_FILE, "w") as f:
        json.dump(targets, f, indent=2)

def today_str():
    return date.today().isoformat()

def fuzzy_match(query, db):
    """Find best match for a food name in the database"""
    query_lower = query.lower().strip()
    
    # Exact match
    if query_lower in db:
        return query_lower, db[query_lower]
    
    # Partial match
    for key in db:
        if query_lower in key.lower() or key.lower() in query_lower:
            return key, db[key]
    
    # Word-by-word match
    query_words = set(query_lower.split())
    best_match = None
    best_score = 0
    for key in db:
        key_words = set(key.lower().split())
        score = len(query_words & key_words)
        if score > best_score:
            best_score = score
            best_match = key
    
    if best_score > 0:
        return best_match, db[best_match]
    
    return None, None

def parse_entry(text, db):
    """Parse '150g chicken breast' or '2 eggs' into macros"""
    import re
    text = text.strip()
    
    # Try to extract amount + unit + food
    # Patterns: "150g chicken", "150 g rice", "2 eggs", "2 scoops protein"
    match = re.match(r'^(\d+(?:\.\d+)?)\s*(g|ml|kg|scoop|unit|x|)?\s*(.+)$', text, re.IGNORECASE)
    if not match:
        return None, f"Couldn't parse: '{text}'"
    
    amount_str, unit, food_name = match.groups()
    amount = float(amount_str)
    unit = (unit or "").lower()
    
    food_key, food = fuzzy_match(food_name, db)
    if not food:
        return None, f"Food not found: '{food_name}'. Add it to the database or use web search."
    
    # Calculate based on unit
    if food["unit"] == "unit" or unit in ("x", "", "unit"):
        # Per unit item (eggs, bananas, etc.)
        multiplier = amount
    elif unit in ("g", "ml", ""):
        # Per 100g/ml
        multiplier = amount / 100.0
    elif unit == "kg":
        multiplier = amount * 10.0
    elif unit == "scoop":
        multiplier = amount
    else:
        multiplier = amount / 100.0
    
    return {
        "food": food_key,
        "amount": f"{amount_str}{unit or ''}",
        "calories": round(food["calories"] * multiplier),
        "protein": round(food["protein"] * multiplier, 1),
        "carbs": round(food["carbs"] * multiplier, 1),
        "fat": round(food["fat"] * multiplier, 1)
    }, None

def cmd_log(items_text):
    db = load_db()
    log = load_log()
    today = today_str()
    
    if today not in log:
        log[today] = {"entries": [], "totals": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0}}
    
    # Split by comma
    items = [i.strip() for i in items_text.split(",") if i.strip()]
    
    logged = []
    errors = []
    
    for item in items:
        entry, err = parse_entry(item, db)
        if err:
            errors.append(err)
            continue
        
        log[today]["entries"].append(entry)
        for macro in ["calories", "protein", "carbs", "fat"]:
            log[today]["totals"][macro] += entry[macro]
        
        logged.append(entry)
    
    save_log(log)
    
    targets = load_targets()
    totals = log[today]["totals"]
    
    # Print results
    if logged:
        print("✅ Logged:")
        for e in logged:
            print(f"  {e['food']} ({e['amount']}): {e['calories']} cal | {e['protein']}g protein | {e['carbs']}g carbs | {e['fat']}g fat")
    
    if errors:
        print("\n⚠️ Not found:")
        for e in errors:
            print(f"  {e}")
    
    # Daily progress
    print(f"\n📊 Today's Total ({today}):")
    for macro in ["calories", "protein", "carbs", "fat"]:
        val = totals[macro]
        target = targets[macro]
        remaining = target - val
        pct = round(val / target * 100)
        bar = "█" * (pct // 10) + "░" * (10 - pct // 10)
        unit = "cal" if macro == "calories" else "g"
        status = "✅" if remaining >= 0 else "⚠️ OVER"
        print(f"  {macro.capitalize():10} [{bar}] {val}{unit}/{target}{unit} ({remaining:+} left) {status}")

def cmd_summary(week=False):
    log = load_log()
    targets = load_targets()
    
    if week:
        days = [(date.today() - timedelta(days=i)).isoformat() for i in range(6, -1, -1)]
        print("📅 Weekly Summary (Last 7 Days):")
        print("-" * 60)
        total_cal = 0
        total_protein = 0
        days_logged = 0
        for d in days:
            if d in log:
                t = log[d]["totals"]
                total_cal += t["calories"]
                total_protein += t["protein"]
                days_logged += 1
                status = "✅" if t["calories"] <= targets["calories"] else "⚠️"
                print(f"  {d}: {t['calories']} cal | {t['protein']}g protein | {t['carbs']}g carbs | {t['fat']}g fat {status}")
            else:
                print(f"  {d}: — (not logged)")
        if days_logged > 0:
            print(f"\n  Average: {total_cal // days_logged} cal/day | {total_protein / days_logged:.0f}g protein/day")
    else:
        today = today_str()
        if today not in log:
            print("Nothing logged today yet.")
            return
        
        t = log[today]["totals"]
        entries = log[today]["entries"]
        
        print(f"📊 Today ({today}):")
        print("-" * 50)
        for e in entries:
            print(f"  {e['food']} ({e['amount']}): {e['calories']} cal | {e['protein']}g P")
        print("-" * 50)
        
        for macro in ["calories", "protein", "carbs", "fat"]:
            val = t[macro]
            target = targets[macro]
            remaining = target - val
            unit = "cal" if macro == "calories" else "g"
            status = "✅" if remaining >= 0 else "⚠️ OVER"
            print(f"  {macro.capitalize():10}: {val}{unit} / {target}{unit} ({remaining:+} remaining) {status}")

def cmd_clear():
    log = load_log()
    today = today_str()
    log[today] = {"entries": [], "totals": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0}}
    save_log(log)
    print(f"✅ Cleared today's log ({today})")

def cmd_targets(calories=None, protein=None, carbs=None, fat=None):
    targets = load_targets()
    if any([calories, protein, carbs, fat]):
        if calories: targets["calories"] = int(calories)
        if protein: targets["protein"] = int(protein)
        if carbs: targets["carbs"] = int(carbs)
        if fat: targets["fat"] = int(fat)
        save_targets(targets)
        print("✅ Targets updated.")
    
    print("🎯 Daily Targets:")
    print(f"  Calories: {targets['calories']} cal")
    print(f"  Protein:  {targets['protein']}g")
    print(f"  Carbs:    {targets['carbs']}g")
    print(f"  Fat:      {targets['fat']}g")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    
    cmd = sys.argv[1].lower()
    
    if cmd == "log":
        if len(sys.argv) < 3:
            print("Usage: log.py log 'food1, food2, ...'")
            sys.exit(1)
        cmd_log(" ".join(sys.argv[2:]))
    
    elif cmd == "summary":
        week = "--week" in sys.argv
        cmd_summary(week=week)
    
    elif cmd == "clear":
        cmd_clear()
    
    elif cmd == "targets":
        # Optional: python3 log.py targets --calories 3050 --protein 200
        import argparse
        parser = argparse.ArgumentParser()
        parser.add_argument("targets_cmd")
        parser.add_argument("--calories", type=int)
        parser.add_argument("--protein", type=int)
        parser.add_argument("--carbs", type=int)
        parser.add_argument("--fat", type=int)
        args = parser.parse_args()
        cmd_targets(args.calories, args.protein, args.carbs, args.fat)
    
    else:
        print(f"Unknown command: {cmd}")
        print(__doc__)
        sys.exit(1)
