process_flag = input("").lower()


bad_words = ["hidden", "bypass", "enc"]

for word in bad_words:
    if word in process_flag:
        print(f"Suspicious!, [{word}] Found.")
