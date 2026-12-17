
import subprocess
import sys

scripts = [
    "main.py",
    "create_tables.py",
    "validation.py",
    "issue_tracking.py"
]

# Run all data processing scripts
for script in scripts:
    print(f"\nRunning {script}...")

    result = subprocess.run([sys.executable, script])

    if result.returncode != 0:
        print(f"Error running {script}. Process stopped.")
        sys.exit(result.returncode)

print("\nRealityCheck setup complete!")
print("Launching dashboard...")

# Launch Streamlit dashboard
subprocess.run([
    sys.executable,
    "-m",
    "streamlit",
    "run",
    "dashboard/app.py"
])