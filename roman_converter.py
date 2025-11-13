t= [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"),
    (1, "I")
]
d= {
    "I": 1, "V": 5, "X": 10,
    "L": 50, "C": 100,
    "D": 500, "M": 1000
}
def itr(num):
    if num <= 0 or num > 3999:
        return "Error Occurred: Enter a number between 1 and 3999"
    x = ""
    for value, symbol in t:
        while num >= value:
            x+= symbol
            num -= value
    return x
def rti(roman):
    roman = roman.upper()
    if not all(ch in d for ch in roman):
        return "Error Occurred: Invalid Roman numeral"

    total = 0
    prev = 0

    for ch in reversed(roman):
        value = d[ch]
        if value < prev:
            total -= value
        else:
            total += value
        prev = value

    return total
def main():
    print("Roman Numeral Converter")

    while True:
        print("\nChoose an option:")
        print("1. Integer to Roman")
        print("2. Roman to Integer")
        print("3. Exit")

        choice = input("Enter choice (1/2/3): ")

        if choice == "1":
            num = int(input("Enter an integer (1-3999): "))
            print("Roman numeral:", itr(num))

        elif choice == "2":
            roman = input("Enter a Roman numeral: ")
            print("Integer value:", rti(roman))

        elif choice == "3":
            print("Exited")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()