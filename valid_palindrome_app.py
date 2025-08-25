def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1  # Adjusted right to len(s) - 1
    while left < right:  # Corrected condition to `left < right`
        # Skip non-alphanumeric characters
        while left < right and not s[left].isalnum():
            print(f"Skipping non-alphanumeric at left: {s[left]} (index {left})")
            left += 1
        while left < right and not s[right].isalnum():
            print(f"Skipping non-alphanumeric at right: {s[right]} (index {right})")
            right -= 1
        # Compare characters
        print(f"Comparing {s[left].lower()} (index {left}) with {s[right].lower()} (index {right})")
        if s[left].lower() != s[right].lower():
            print("Characters do not match. Not a palindrome.")
            return False
        left += 1
        right -= 1
    print("String is a palindrome.")
    return True

if __name__ == "__main__":
    s = input("Enter a string: ")
    res = is_palindrome(s)
    print("true" if res else "false")