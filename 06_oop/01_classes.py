"""
Stage 6 — Object-Oriented Programming
Run: python3 06_oop/01_classes.py
"""

class Dog:
    species = "Canis familiaris"          # class attribute (shared)

    def __init__(self, name: str, age: int) -> None:
        self.name = name                  # instance attribute
        self.age = age

    def bark(self) -> str:
        return f"{self.name} says woof!"

    def __repr__(self) -> str:
        return f"Dog(name={self.name!r}, age={self.age})"


d = Dog("Rex", 4)
print(d.bark())
print(d)

# --- Inheritance ---
class Puppy(Dog):
    def __init__(self, name: str) -> None:
        super().__init__(name, age=0)

    def bark(self) -> str:
        return f"{self.name} says yip!"

p = Puppy("Buddy")
print(p.bark())
print(isinstance(p, Dog))   # True


# --- TODO 1 ---
# Create class Rectangle with width, height.
# Methods: area(), perimeter(). Test with Rectangle(3, 4).

# --- TODO 2 ---
# Create class Square(Rectangle) where __init__ takes just `side`
# and calls super().__init__(side, side).

# --- TODO 3 (Mini-project: Bank Account) ---
# class Account:
#   - __init__(self, owner, balance=0)
#   - deposit(amount), withdraw(amount)  -> raise ValueError on invalid input
#   - __str__ shows owner and balance
# class SavingsAccount(Account):
#   - extra method add_interest(rate) that increases balance by balance * rate
