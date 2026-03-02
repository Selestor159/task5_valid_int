def get_positive_integer():

    while True:
        try:

            user_input = input("Введите положительное целое число: ")
            number = int(user_input)

            if number > 0:
                return number
            else:
                print("Ошибка: Должно быть положительное целое числом (больше 0).")

        except ValueError:
            print("Ошибка: введите корректное целое число.")



if __name__ == "__main__":

    result = get_positive_integer()
    print(f"Спасибо! Вы ввели положительное целое число: {result}")