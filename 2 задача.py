class WaterIntake:
    """
    Клас для відстеження споживання води протягом дня.
    """

    def __init__(self, daily_norm: int, drank_amount: int = 0):
        self.daily_norm = daily_norm
        self.drank_amount = drank_amount

    @property
    def daily_norm(self):
        return self.__daily_norm

    @daily_norm.setter
    def daily_norm(self, value):
        if value <= 0:
            raise ValueError("Денна норма має бути більшою за нуль!")
        self.__daily_norm = value

    @property
    def drank_amount(self):
        return self.__drank_amount

    @drank_amount.setter
    def drank_amount(self, value):
        if value < 0:
            raise ValueError("Кількість випитої води не може бути від’ємною!")
        self.__drank_amount = value

    # --- Основна логіка ---

    def calculate_remaining(self) -> int:
        """Повертає залишок або 0, якщо норму виконано/перевищено."""
        remaining = self.__daily_norm - self.__drank_amount
        return max(0, remaining)

    def __str__(self):
        return f"Норма: {self.__daily_norm}мл | Випито: {self.__drank_amount}мл"


# --- Блок демонстрації (Main) ---

if __name__ == "__main__":
    print("--- Трекер споживання води ---")

    try:
        norm = int(input("Введіть вашу денну норму (мл): "))
        already_drank = int(input("Скільки ви вже випили сьогодні (мл): "))

        tracker = WaterIntake(norm, already_drank)
        print(f"\nСтатус: {tracker}")

        remaining = tracker.calculate_remaining()

        # Розширена логіка перевірки результату
        if tracker.drank_amount > tracker.daily_norm:
            overfill = tracker.drank_amount - tracker.daily_norm
            print(f"Чудово! Ви ПЕРЕВИЩИЛИ норму на {overfill} мл. Гідратація на висоті!")
            
        elif tracker.drank_amount == tracker.daily_norm:
            print("Вітаємо! Ви ВИКОНАЛИ норму на 100%. План на день досягнуто!")
            
        else:
            print(f"Вам ЗАЛИШИЛОСЯ випити: {remaining} мл. Не забувайте про воду!")

        # Демонстрація помилки для сетера
        print("\n--- Спроба встановити некоректні дані ---")
        tracker.drank_amount = -50

    except ValueError as e:
        print(f"Помилка валідації: {e}")
    except Exception as e:
        print(f"Виникла непередбачувана помилка: {e}")