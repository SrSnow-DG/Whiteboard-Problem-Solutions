# Guillermo Montiel
# NeetCode - Arrays & Hashing - Contains Duplicate
# Returns True if the list of integers contains any duplicate value.

def containsDuplicate(nums):
    seen = set()
    for value in nums:
        if value in seen:
            return True
        seen.add(value)
    return False


def main():
    tests = [
        [1, 2, 3, 4],
        [1, 2, 3, 1],
        [5, 5, 5, 5],
        [],
    ]

    for arr in tests:
        print("Array:", arr, "-> containsDuplicate:", containsDuplicate(arr))


if __name__ == "__main__":
    main()
