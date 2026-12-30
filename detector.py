flag = "powershell -WindowStyle Hidden"
process_flag = input("").lower()

if "hidden" in process_flag:
    print("Suspicious!")