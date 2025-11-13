# Guillermo Montiel          
# Lab #11 - twoSum
# Solves the Two Sum problem in four different ways.

def twoSumLoops(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return None


def twoSumDict(nums, target):
    seen = {}
    for i, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], i]
        seen[value] = i
    return None


def twoSumLoopsAll(nums, target):
    pairs = []
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                pairs.append([i, j])
    return pairs


def twoSumDictAll(nums, target):
    pairs = []
    seen = {}
    for i, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            for idx in seen[complement]:
                pairs.append([idx, i])
        if value in seen:
            seen[value].append(i)
        else:
            seen[value] = [i]
    return pairs


def main():
    nums = [2, 7, 11, 15, 3, 6, 4, 5]
    target = 9

    print("Array:", nums)
    print("Target:", target)

    print("twoSumLoops:", twoSumLoops(nums, target))
    print("twoSumDict:", twoSumDict(nums, target))
    print("twoSumLoopsAll:", twoSumLoopsAll(nums, target))
    print("twoSumDictAll:", twoSumDictAll(nums, target))


if __name__ == "__main__":
    main()
