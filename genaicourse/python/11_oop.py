# Topic: Object-Oriented Programming (OOP)
from abc import ABC, abstractmethod

# Class
class BankAccount:
    # Constructor
    def __init__(self, owner, balance=0):
        # Encapsulation: "private" by convention with underscore
        self._balance = balance
        self.owner = owner

    # Method operating on object state
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self._balance += amount
        return self._balance

    # Getter to read encapsulated state
    def get_balance(self):
        return self._balance

# Inheritance
class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0, rate=0.02):
        super().__init__(owner, balance)
        self.rate = rate
    # Polymorphism: override method
    def deposit(self, amount):
        total = super().deposit(amount)
        # interest applied after deposit
        self._balance += self.rate * amount
        return self._balance

# Abstraction via base class interface
class Notifier(ABC): # Inheriting from ABC to make it abstract base class
    @abstractmethod
    def notify(self, message):
        pass # raise NotImplementedError("implement in subclass")

class EmailNotifier(Notifier):
    def notify(self, message):
        return f"email sent: {message}"

# Object creation
acct = SavingsAccount("Alice", balance=100)
acct.deposit(50)
bal = acct.get_balance()
note = EmailNotifier().notify("balance updated")

# Simple Class Example
class Car:
    def start(self):
        return "engine on"

c = Car()
msg = c.start()

# Constructor Example
class User:
    def __init__(self, name):
        self.name = name
u = User("Alice")

# Encapsulation Example
class Counter:
    def __init__(self):
        self._value = 0
    def increment(self):
        self._value += 1
    def value(self):
        return self._value
ctr = Counter(); ctr.increment(); v = ctr.value()

# Inheritance Example
class Shape:
    def area(self):
        return 0
class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w; self.h = h
    def area(self):
        return self.w * self.h
area_rect = Rectangle(2, 3).area()

# Polymorphism Example
class Animal:
    def speak(self): return "..."
class Dog(Animal):
    def speak(self): return "woof"
class Cat(Animal):
    def speak(self): return "meow"
def say(a): return a.speak()
sounds = [say(Dog()), say(Cat())]
