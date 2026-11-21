with open("lab_11/alphabet.txt", "w") as file:
    order = 1
    upper_ascii = 65
    lower_ascii = 97
    while order <= 26:
        line = f"{order:02}: {chr(upper_ascii)} {chr(lower_ascii)}\n"
        order += 1
        upper_ascii += 1
        lower_ascii += 1
        file.write(line)

