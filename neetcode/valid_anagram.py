# Guillermo Montiel
# NeetCode - Arrays & Hashing - Valid Anagram
# Checks if two strings are anagrams of each other.

def isAnagram(s, t):
    if len(s) != len(t):
        return False

    count = {}

    for ch in s:
        count[ch] = count.get(ch, 0) + 1

    for ch in t:
        if ch not in count:
            return False
        count[ch] -= 1
        if count[ch] == 0:
            del count[ch]

    return len(count) == 0


def main():
    tests = [
        ("anagram", "nagaram"),
        ("rat", "car"),
        ("listen", "silent"),
        ("aacc", "ccac"),
    ]

    for s, t in tests:
        print(f"s = {s!r}, t = {t!r} -> isAnagram:", isAnagram(s, t))


if __name__ == "__main__":
    main()
