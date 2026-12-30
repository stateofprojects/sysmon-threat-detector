import subprocess
import time 

result = subprocess.run("wevtutil qe Microsoft-Windows-Sysmon/Operational /c:50 /rd:true /f:text", shell=True, check=True, capture_output=True, text=True, encoding="utf-8", errors = "replace")
process_flag = result.stdout.lower()

bad_words = ["hidden", "bypass", "enc"]

for word in bad_words:
    if word in process_flag:
        print(f"Suspicious!, [{word}] Found.")
