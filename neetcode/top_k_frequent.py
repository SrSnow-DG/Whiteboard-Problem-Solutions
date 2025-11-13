# Guillermo Montiel
# NeetCode - Arrays & Hashing - Top K Frequent Elements
# Returns the k most frequent elements in the list.

def topKFrequent(nums, k):
    freq = {}
    for value in nums:
        freq[value] = freq.get(value, 0) + 1

    # Convert to list of (value, count) and sort by count descending
    items = list(freq.items())
    items.sort(key=lambda pair: pair[1], reverse=True)

    result = []
    for i in range(min(k, len(items))):
        result.append(items[i][0])

    return result


def main():
    tests = [
        ([1, 1, 1, 2, 2, 3], 2),
        ([1], 1),
        ([4, 4, 4, 2, 2, 3, 3, 3], 1),
        ([5, 6, 7, 8, 5, 6, 5], 3),
    ]

    for nums, k in tests:
        print("nums =", nums, "| k =", k, "->", topKFrequent(nums, k))


if __name__ == "__main__":
    main()
