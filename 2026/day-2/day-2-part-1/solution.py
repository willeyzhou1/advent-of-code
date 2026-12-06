def solution():
    pointer = 0
    letters = ["r", "o", "y", "g", "b", "v"]
    total = 0
    with open("file.txt") as file:
        file = list(file)
        for i in range(len(file[0])):
            count = 1
            pointer = (pointer + 1) % len(letters)
            while file[0][i] != letters[pointer]:
                print(file[0][i])
                count += 1
                pointer = (pointer + 1) % len(letters)
            total += count
    print(total)

solution()