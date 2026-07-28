import random
import string
import math
from colorama import init, Fore, Style
import pyperclip

# Initialize colorama
init(autoreset=True)


class PasswordGenerator:

    def __init__(self):
        pass

    def calculate_entropy(self, length, charset_size):
        """
        Calculate password entropy in bits.
        """
        if charset_size == 0:
            return 0

        return round(length * math.log2(charset_size), 2)

    def password_strength(self, entropy):

        if entropy < 40:
            return "Weak"

        elif entropy < 60:
            return "Fair"

        elif entropy < 80:
            return "Good"

        elif entropy < 100:
            return "Strong"

        else:
            return "Military Grade"

    def generate_password(
            self,
            length,
            uppercase=True,
            lowercase=True,
            digits=True,
            symbols=True
    ):

        if length <= 0:
            raise ValueError("Password length must be greater than zero.")

        selected_sets = []

        if uppercase:
            selected_sets.append(string.ascii_uppercase)

        if lowercase:
            selected_sets.append(string.ascii_lowercase)

        if digits:
            selected_sets.append(string.digits)

        if symbols:
            selected_sets.append(string.punctuation)

        if not selected_sets:
            raise ValueError("Select at least one character type.")

        if length < len(selected_sets):
            raise ValueError(
                "Password length is too short for selected character types."
            )

        password = []

        # Guarantee at least one character from every selected type
        for charset in selected_sets:
            password.append(random.choice(charset))

        all_characters = "".join(selected_sets)

        while len(password) < length:
            password.append(random.choice(all_characters))

        random.shuffle(password)

        return "".join(password)

    def charset_size(
            self,
            uppercase,
            lowercase,
            digits,
            symbols
    ):

        size = 0

        if uppercase:
            size += len(string.ascii_uppercase)

        if lowercase:
            size += len(string.ascii_lowercase)

        if digits:
            size += len(string.digits)

        if symbols:
            size += len(string.punctuation)

        return size

    def save_password(self, password):

        with open("passwords.txt", "a", encoding="utf-8") as file:
            file.write(password + "\n")


def yes_no(message):

    while True:

        value = input(message).strip().lower()

        if value in ["y", "yes"]:
            return True

        if value in ["n", "no"]:
            return False

        print("Enter y or n.")


def main():

    generator = PasswordGenerator()

    print("=" * 55)
    print("🔐 SMART PASSWORD GENERATOR PRO")
    print("=" * 55)

    while True:

        try:

            length = int(input("\nPassword Length: "))

            uppercase = yes_no("Include Uppercase? (y/n): ")
            lowercase = yes_no("Include Lowercase? (y/n): ")
            digits = yes_no("Include Numbers? (y/n): ")
            symbols = yes_no("Include Symbols? (y/n): ")

            total = int(input("How many passwords?: "))

            show_password = yes_no("Show Passwords? (y/n): ")

            print("\n")

            for i in range(total):

                password = generator.generate_password(
                    length,
                    uppercase,
                    lowercase,
                    digits,
                    symbols
                )

                charset = generator.charset_size(
                    uppercase,
                    lowercase,
                    digits,
                    symbols
                )

                entropy = generator.calculate_entropy(
                    len(password),
                    charset
                )

                strength, color = generator.password_strength(entropy)

                print("-" * 55)

                print(f"Password {i+1}")

                if show_password:
                    print("Password :", password)
                else:
                    print("Password :", "*" * len(password))

                print(color + f"Strength : {strength}")

                print(f"Entropy : {entropy} bits")

                generator.save_password(password)

            print("-" * 55)

            if yes_no("\nCopy last password to clipboard? (y/n): "):
                pyperclip.copy(password)
                print(Fore.GREEN + "✓ Password copied successfully!")

            print(
                Fore.CYAN +
                "\nAll passwords saved in passwords.txt"
            )

            if not yes_no("\nGenerate again? (y/n): "):
                print(Fore.GREEN + "\nThank you for using Smart Password Generator!")
                break

        except ValueError as error:
            print(Fore.RED + f"\nError: {error}")

        except KeyboardInterrupt:
            print("\n\nProgram terminated.")
            break


if __name__ == "__main__":
    main()