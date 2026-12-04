"""Run every lab and refresh the reports/ folder. Usage: python run_all.py"""
import runpy
import sys

for lab in ("lab01_indirect_injection", "lab02_system_prompt_leak", "lab03_rag_poisoning"):
    print(f"\n==================== {lab} ====================")
    sys.argv = [f"labs/{lab}/run.py"]
    runpy.run_path(f"labs/{lab}/run.py", run_name="__main__")
