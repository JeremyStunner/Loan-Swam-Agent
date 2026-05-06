import json
from pathlib import Path

score = 0.0
checks = []

OUTPUT_PATH = Path("/logs/agent/output.json")

def add_check(name, condition, weight):
    global score
    checks.append((name, condition, weight))
    if condition:
        score += weight

# Check 1: Output exists
add_check("output_file_exists", OUTPUT_PATH.exists(), 0.2)

if OUTPUT_PATH.exists():
    try:
        data = json.loads(OUTPUT_PATH.read_text())

        # Check 2: Structure
        has_keys = "monthly_metrics" in data and "overall_metrics" in data
        add_check("valid_top_level_keys", has_keys, 0.2)

        if has_keys:
            monthly = data["monthly_metrics"]

            # Check 3: All 6 months present
            add_check("all_months_present", len(monthly) == 6, 0.2)

            # Check 4: Each month has required fields
            valid_months = True
            for m in monthly:
                if not all(k in m for k in ["month", "average_loan", "default_rate"]):
                    valid_months = False
                    break
            add_check("valid_month_structure", valid_months, 0.2)

            # Check 5: Overall metrics present
            overall = data["overall_metrics"]
            has_overall = "average_loan" in overall and "default_rate" in overall
            add_check("overall_metrics_present", has_overall, 0.2)

    except Exception:
        add_check("valid_json", False, 0.2)

# Write score
Path("/logs/verifier").mkdir(parents=True, exist_ok=True)
Path("/logs/verifier/reward.txt").write_text(str(round(score, 4)))

# Print results
for name, passed, weight in checks:
    print(f"{name}: {'PASS' if passed else 'FAIL'} ({weight})")