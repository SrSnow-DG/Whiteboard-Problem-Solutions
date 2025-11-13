# Guillermo Montiel
# Lab #11 - fizzBuzz
# Solves the FizzBuzz problem using modulus and dictionary approaches (with Bazz for 7).

def fizzBuzzModulus(n):
    result = []
    for i in range(1, n + 1):
        s = ""
        if i % 3 == 0:
            s += "Fizz"
        if i % 5 == 0:
            s += "Buzz"
        if i % 7 == 0:
            s += "Bazz"
        if s == "":
            s = str(i)
        result.append(s)
    return result


def fizzBuzzDict(n):
    result = []
    rules = {
        3: "Fizz",
        5: "Buzz",
        7: "Bazz"
    }
    for i in range(1, n + 1):
        s = ""
        for divisor, word in rules.items():
            if i % divisor == 0:
                s += word
        if s == "":
            s = str(i)
        result.append(s)
    return result


def main():
    user_input = input("Enter a positive integer: ")
    n = int(user_input)

    print("Modulus approach:")
    print(fizzBuzzModulus(n))

    print("Dictionary approach:")
    print(fizzBuzzDict(n))


if __name__ == "__main__":
    main()
