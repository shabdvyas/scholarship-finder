"""Scholarship Finder - find scholarships matching marks, income and category.
Usage: python3 scholarship_finder.py demo
       python3 scholarship_finder.py
"""
import sys

SCHOLARSHIPS = [
    {"name": "National Merit Scholarship", "min_pct": 90, "max_income": 800000, "category": "Any", "amount": 50000},
    {"name": "State Talent Scholarship", "min_pct": 80, "max_income": 500000, "category": "Any", "amount": 25000},
    {"name": "Girls Education Grant", "min_pct": 60, "max_income": 600000, "category": "Female", "amount": 30000},
    {"name": "Sports Excellence Award", "min_pct": 50, "max_income": 1000000, "category": "Sports", "amount": 20000},
    {"name": "First-Generation Learner Aid", "min_pct": 55, "max_income": 300000, "category": "Any", "amount": 40000},
    {"name": "STEM Innovators Scholarship", "min_pct": 85, "max_income": 1200000, "category": "Any", "amount": 75000},
]

def find(pct, income, category="Any"):
    matches = []
    for s in SCHOLARSHIPS:
        if pct >= s["min_pct"] and income <= s["max_income"] and (s["category"] == "Any" or s["category"] == category):
            matches.append(s)
    return sorted(matches, key=lambda x: x["amount"], reverse=True)

def demo():
    profiles = [
        ("Aarav Sharma", 92, 400000, "Any"),
        ("Priya Patel", 65, 500000, "Female"),
        ("Rohan Kumar", 52, 250000, "Any"),
    ]
    print("=== Scholarship Finder (Demo) ===")
    for name, pct, income, cat in profiles:
        matches = find(pct, income, cat)
        total = sum(m["amount"] for m in matches)
        print(f"\n{name} ({pct}%, income Rs.{income}): {len(matches)} match(es), up to Rs.{total}")
        for m in matches:
            print(f"  - {m['name']}: Rs.{m['amount']} (needs {m['min_pct']}%)")

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo(); return
    try:
        pct = float(input("Your percentage: "))
        income = float(input("Family annual income (Rs.): "))
    except ValueError:
        print("Please enter numbers only."); return
    cat = input("Category (Any/Female/Sports): ").strip() or "Any"
    matches = find(pct, income, cat)
    if not matches:
        print("No scholarships match your profile yet. Try improving your percentage.")
    for m in matches:
        print(f"- {m['name']}: Rs.{m['amount']}")

if __name__ == "__main__":
    main()
