try:
    with open("lab_11/titles.txt") as file:
        lines = file.readlines()
        for line in lines:
            print(line.strip("\n"))
except:
    print("ERROR!")

