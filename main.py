# Python Multi-Tool Application

import number_guessing
import word_counter


def main():

    while True:

        print("\n" + "=" * 40)
        print("       PYTHON MULTI-TOOL APP")
        print("=" * 40)

        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        print("=" * 40)

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":

            print("\nStarting Number Guessing Game...")
            number_guessing.main()

        elif choice == "2":

            print("\nStarting Word Counter...")
            word_counter.main()

        elif choice == "3":

            print("\nThank you for using Python Multi-Tool App!")
            print("Goodbye!")
            break

        else:

            print("\nInvalid choice! Please select 1, 2 or 3.")


if __name__ == "__main__":
    main()