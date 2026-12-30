names = ["Mohamed", "Tleen", "Tamim", "Asmaa", "Ahmed"]

with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

print("Names in file:")
with open("names.txt", "r") as file:
    for line in file:
        print(line.strip())