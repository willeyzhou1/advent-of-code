def solution():
    pointer = 0
    letters_dict = {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    letters = ["r", "o", "y", "g", "b", "v"]
    total = 0
    with open("file.txt") as file:
        file = file.read()
        file = sorted(file, key=letters_dict.get, reverse=True)
        print(file)
        for i in range(len(file)):
            count = 1
            pointer = (pointer + 1) % len(letters)
            while file[i] != letters[pointer]:
                print(file[i])
                count += 1
                pointer = (pointer + 1) % len(letters)
            total += count
    print(total)

solution()