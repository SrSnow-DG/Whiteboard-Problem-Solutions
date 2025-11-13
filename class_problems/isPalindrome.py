# Guillermo Montiel
# Lab #11 - isPalindrome
# Checks if a string is a palindrome using iterative and recursive approaches.

def isPalindromeIterative(s):
    left = 0
    right = len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True


def isPalindromeRecursive(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return isPalindromeRecursive(s[1:-1])


def main():
    text = input("Enter a string: ")

    print("Iterative:", isPalindromeIterative(text))
    print("Recursive:", isPalindromeRecursive(text))


if __name__ == "__main__":
    main()
