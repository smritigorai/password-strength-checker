while True:

    print("\n===================================")
    print("      PASSWORD STRENGTH CHECKER")
    print("===================================")

    # Take password input
    password = input("\nEnter your password: ")

    # Initialize variables
    has_uppercase = False
    has_lowercase = False
    has_number = False
    has_special = False

    # Check each character
    for char in password:

        if char.isupper():
            has_uppercase = True

        elif char.islower():
            has_lowercase = True

        elif char.isdigit():
            has_number = True

        elif not char.isalnum() and not char.isspace():
            has_special = True

    # Check password length
    length = len(password)

    # PASSWORD ANALYSIS
    print("\n========== PASSWORD ANALYSIS ==========")

    print("Length:", "Passed" if length >= 8 else "Failed")

    print("Uppercase Letter:",
          "Passed" if has_uppercase else "Failed")

    print("Lowercase Letter:",
          "Passed" if has_lowercase else "Failed")

    print("Number:",
          "Passed" if has_number else "Failed")

    print("Special Character:",
          "Passed" if has_special else "Failed")

    # PASSWORD STRENGTH RESULT
    print("\n========== RESULT ==========")

    if (length >= 8 and has_uppercase and
            has_lowercase and has_number and has_special):

        print("Password Strength: STRONG")

    elif length >= 8 and has_lowercase and has_number:

        print("Password Strength: MEDIUM")

    else:
        print("Password Strength: WEAK")

    # SUGGESTIONS
    print("\n========== SUGGESTIONS ==========")

    if length < 8:
        print("- Use at least 8 characters.")

    if not has_uppercase:
        print("- Add an uppercase letter (A-Z).")

    if not has_lowercase:
        print("- Add a lowercase letter (a-z).")

    if not has_number:
        print("- Add a number (0-9).")

    if not has_special:
        print("- Add a special character (@, #, $, %).")

    if (length >= 8 and has_uppercase and
            has_lowercase and has_number and has_special):

        print("Great! Your password meets all five checks.")

    # ASK USER TO CONTINUE
    choice = input(
        "\nDo you want to check another password? (yes/no): "
    )

    if choice.strip().lower() != "yes":

        print("\nThank you for using Password Strength Checker!")
        print("Program Closed.")
        break
