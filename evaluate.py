import os, sys, json, subprocess

score = 0
results = []

# Check 1: app.py exists - 20 marks
if os.path.exists("app.py"):
    score += 20
    results.append("app.py exists: PASS +20")
else:
    results.append("app.py exists: FAIL +0")

# Check 2: app.py runs - 30 marks
try:
    r = subprocess.run([sys.executable, "app.py"], capture_output=True, text=True, timeout=10)
    if r.returncode == 0:
        score += 30
        results.append("app.py runs: PASS +30")
    else:
        results.append(f"app.py runs: FAIL +0 - {r.stderr}")
except Exception as e:
    results.append(f"app.py runs: FAIL +0 - {e}")

# Check 3: add() logic - 30 marks
try:
    sys.path.insert(0, ".")
    from app import add
    if add(2, 3) == 5 and add(0, 0) == 0:
        score += 30
        results.append("add() logic: PASS +30")
    else:
        results.append("add() logic: FAIL +0 - wrong output")
except Exception as e:
    results.append(f"add() logic: FAIL +0 - {e}")

# Check 4: README exists - 20 marks
if os.path.exists("README.md"):
    score += 20
    results.append("README exists: PASS +20")
else:
    results.append("README exists: FAIL +0")

report = {
    "score": score,
    "total": 100,
    "pass_threshold": 70,
    "status": "PASS" if score >= 70 else "FAIL",
    "checks": results
}

with open("evaluation_report.json", "w") as f:
    json.dump(report, f, indent=2)

with open("evaluation_report.txt", "w") as f:
    f.write(f"Evaluation Report\nScore: {score}/100\nStatus: {report['status']}\n\n")
    for r in results:
        f.write(r + "\n")

print(f"Score: {score}/100 - {report['status']}")
print("\n".join(results))
sys.exit(0 if score >= 70 else 1)
