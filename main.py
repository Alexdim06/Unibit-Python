from models import Calculator


def read_number(prompt):
    while True:
        user_input = input(prompt)
        try:
            return float(user_input)
        except ValueError:
            print("Моля, въведете валидно число.")


def main():
    calculator = Calculator()

    while True:
        print("\n=== Лесен калкулатор ===")
        print("1. Събиране")
        print("2. Изваждане")
        print("3. Умножение")
        print("4. Деление")
        print("5. Изход")

        choice = input("Изберете опция (1-5): ").strip()

        if choice == "5":
            print("Довиждане!")
            break

        if choice in {"1", "2", "3", "4"}:
            first_number = read_number("Въведете първото число: ")
            second_number = read_number("Въведете второто число: ")

            try:
                if choice == "1":
                    result = calculator.add(first_number, second_number)
                    operation = "+"
                elif choice == "2":
                    result = calculator.subtract(first_number, second_number)
                    operation = "-"
                elif choice == "3":
                    result = calculator.multiply(first_number, second_number)
                    operation = "*"
                else:
                    result = calculator.divide(first_number, second_number)
                    operation = "/"

                print(f"Резултат: {first_number} {operation} {second_number} = {result}")
            except ValueError as error:
                print(f"Грешка: {error}")
        else:
            print("Невалиден избор. Моля, изберете число от 1 до 5.")


if __name__ == "__main__":
    main()
