def solution():
    # parse input
    coords = []
    max_num = 0
    with open("file.txt") as file:
        for line in file:
            coords.append(line.strip().split(","))
    coords = [[int(s[0]), int(s[1])] for s in coords]
    print(coords)

    
        

    print(max_num)

solution()