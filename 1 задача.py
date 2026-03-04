import math

class Cylinder:
    """
    Клас для обчислення об’єму циліндра.
    Демонструє інкапсуляцію через властивості (properties) та валідацію.
    """

    def __init__(self, radius: float, height: float):
        # Використовуємо сетери навіть при ініціалізації
        self.radius = radius
        self.height = height

    # --- Робота з радіусом (radius) ---

    @property
    def radius(self):
        return self.__radius

    @radius.setter
    def radius(self, value):
        # Ця умова спрацює на БУДЬ-ЯКЕ число <= 0
        if value <= 0:
            raise ValueError(f"Радіус ({value}) повинен бути більшим за нуль!")
        self.__radius = value

    # --- Робота з висотою (height) ---

    @property
    def height(self):
        return self.__height

    @height.setter
    def height(self, value):
        # Ця умова спрацює на БУДЬ-ЯКЕ число <= 0
        if value <= 0:
            raise ValueError(f"Висота ({value}) повинна бути більшою за нуль!")
        self.__height = value

    def calculate_volume(self) -> float:
        """V = π * r^2 * h"""
        return math.pi * (self.__radius ** 2) * self.__height

    def __str__(self):
        return f"Cylinder(r={self.__radius}, h={self.__height})"


# --- Блок демонстрації (Main) ---

if __name__ == "__main__":
    print("--- Програма розрахунку об’єму циліндра ---")

    try:
        # 1. Спроба отримати дані від користувача
        r = float(input("Введіть радіус: "))
        h = float(input("Введіть висоту: "))

        # Створення об'єкта (валідація спрацює вже тут, якщо введені мінуси)
        cyl = Cylinder(r, h)

        print(f"Об'єкт створено: {cyl}")
        print(f"Об'єм циліндра: {cyl.calculate_volume():.2f}")

        # 2. Демонстрація захисту (спроба змінити на будь-яке некоректне значення)
        print("\n--- Перевірка захисту сетера ---")
        new_h = float(input("Спробуйте ввести некоректну висоту для зміни (напр. -10): "))
        cyl.height = new_h 

    except ValueError as e:
        # Сюди потраплять ВСІ помилки, де число <= 0
        print(f"Відхилено! {e}")
    except Exception as e:
        print(f"Виникла непередбачувана помилка: {e}")