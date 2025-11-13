# Guillermo Montiel
# Lab #11 - reverseString
# Reverses a string using iterative and recursive approaches.

def reverseIterative(s):
    result = ""
    index = len(s) - 1
    while index >= 0:
        result += s[index]
        index -= 1
    return result


def reverseRecursive(s):
    if len(s) <= 1:
        return s
    return reverseRecursive(s[1:]) + s[0]


def main():
    text = input("Please Enter a String: ")
    answer1 = reverseIterative(text)
    print("Iterative:", answer1)
    answer2 = reverseRecursive(text)
    print("Recursive:", answer2)


if __name__ == "__main__":
    main()
