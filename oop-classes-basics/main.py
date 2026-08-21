"""Demonstrates the Car, Laptop, and Kettle classes, including how each
raises ValueError when given invalid arguments."""
from classes import Car, Laptop, Kettle


if __name__ == "__main__":
    car = Car(speed=40, power=1000)
    laptop = Laptop(brand="Redmi", battery_capacity=5100)
    kettle = Kettle(volume=2.5)

    try:
        print(car.adjust_speed(-20))  # negative speed is invalid
    except ValueError as e:
        print(f"Ошибка: {e}")

    try:
        print(laptop.gaming(-5))  # negative duration is invalid
    except ValueError as e:
        print(f"Ошибка: {e}")

    try:
        print(kettle.fill(6))  # exceeds kettle volume (2.5 L)
    except ValueError as e:
        print(f"Ошибка: {e}")
