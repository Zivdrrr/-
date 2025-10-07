n = int(input("Введи n: "))

low = 1
high = n
steps = 0

print(f"Число від 1 до {n}. Я спробую його вгадати.")

while True:
    steps += 1
    guess = (low + high) // 2
    print(f"\nМій варіант №{steps}: {guess}")
    
    answer = input("Це твоє число? (yes/high/low): ").strip().lower()
    
    if answer == "yes":
        print(f"\nЯ вгадав твоє число {guess} за {steps} спроб!")
        break
    elif answer == "high":
        low = guess + 1
    elif answer == "low":
        high = guess - 1
    else:
        print("Введи лише: 'yes', 'high' або 'low'.")

    if low > high:
        print("\nПомилка")
        break
