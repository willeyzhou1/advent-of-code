from collections import defaultdict

def solution():
    outputs = []
    order = []
    with open("file.txt") as file:
        for line in file:
            line = line.strip().split(" ")
            outputs.append(line)

    keys = defaultdict(list)
    for output in outputs:
        order.append(output[0][0:len(output[0]) - 1])
        for i in range(1, len(output)):
            keys[output[0][0:len(output[0]) - 1]].append(output[i])

    print(order)
    count = 0
    def recurse(curr_key, seen):
        nonlocal count
        if curr_key in seen:
            return

        seen = seen | {curr_key}
        if "out" in keys[curr_key]:
            count += 1
            return
        for path in keys[curr_key]:
            if order.index(curr_key) < order.index(path): 
                recurse(path, seen)
    
    recurse(next(iter(keys)), set())
    print(count)
solution()


