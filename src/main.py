from datetime import date
from utils import add, subtract, multiply, divide

if __name__ == "__main__":
    print("Name: Mahady Riyad")
    print(f"Date: {date.today()}")

    a = 12
    b = 4

    print(f"{a} + {b} = {add(a, b)}")
    print(f"{a} - {b} = {subtract(a, b)}")
    print(f"{a} * {b} = {multiply(a, b)}")
    print(f"{a} / {b} = {divide(a, b)}")
