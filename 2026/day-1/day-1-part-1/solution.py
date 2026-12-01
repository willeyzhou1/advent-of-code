def solution():
    nums = dict()
    with open("file.txt") as file:
        for line in file:
            nums[int(line)] = nums.get(int(line), 0) + 1
    new_nums = list(dict(sorted(nums.items(), key=lambda item: item[1], reverse=True)).keys())
    print(new_nums)
    total = 1
    for i in range(0, 3):
        total *= new_nums[i]
    print(total)

solution()