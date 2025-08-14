
# utils.py
import json
from pathlib import Path
import pandas as pd

# Path to store user profiles
DATA_FILE = Path("data/user_profiles.json")
DATA_FILE.parent.mkdir(exist_ok=True, parents=True)

# Create file if it doesn't exist
if not DATA_FILE.exists():
    DATA_FILE.write_text("[]", encoding="utf-8")


def load_profiles():
    """Load all saved user profiles."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_profile(profile):
    """Save a new user profile."""
    profiles = load_profiles()

    # Prevent duplicate profiles by name
    profiles = [p for p in profiles if p.get("name") != profile.get("name")]
    profiles.append(profile)

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(profiles, f, indent=2)


def simple_budget(income, expenses=None, savings_target_pct=None):
    """
    Returns a simple budget distribution.
    income: total monthly income
    expenses: dict of fixed expenses
    savings_target_pct: optional target percentage for savings (0–1)
    """
    expenses = expenses or {}
    fixed = sum(expenses.values()) if expenses else 0
    disposable = max(0, income - fixed)

    savings_pct = savings_target_pct if savings_target_pct is not None else 0.2
    savings = disposable * savings_pct
    investments = disposable * 0.3
    spending = disposable - savings - investments

    return {
        "income": round(income, 2),
        "fixed_expenses": round(fixed, 2),
        "savings": round(savings, 2),
        "investments": round(investments, 2),
        "spending": round(spending, 2)
    }


def estimate_tax_annual(annual_income, country="IN"):
    """
    Very simple illustrative tax slab (not accurate for real taxation).
    Currently supports India (IN).
    """
    if country == "IN":
        if annual_income <= 250000:
            tax = 0
        elif annual_income <= 500000:
            tax = 0.05 * (annual_income - 250000)
        elif annual_income <= 1000000:
            tax = 12500 + 0.2 * (annual_income - 500000)
        else:
            tax = 112500 + 0.3 * (annual_income - 1000000)
        return round(tax, 2)

    # Default for unsupported countries
    return 0.0


def conversation_template(user_msg, assistant_msg):
    """Creates a chat message dictionary."""
    return {
        "user": user_msg.strip(),
        "assistant": assistant_msg.strip()
    }
