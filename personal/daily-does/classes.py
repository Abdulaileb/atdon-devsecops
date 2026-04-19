# # Classese

# class Employee:
#     raise_amount = 1.05
#     def __init__(self, first, last, age, salary):
#         self.first = first
#         self.last = last
#         self.age = age
#         self.salary = salary

#     def full_name(self):
#         return "{} {}".format(self.first, self.last)
    
#     ## adding the method for applying raise to the salary

#     def apply_raise(self):
#         self.salary = int(self.salary * self.raise_amount)


# emp1 = Employee(salary=50000, first="jane", last="doe", age=30)

# # emp1.apply_raise=1.20
# Employee.raise_amount = 2.0
# print(Employee.raise_amount)
# print(emp1.raise_amount)

# # emp1 = Employee(first="jane", last="doe", age=30, salary=50000)
# # emp1.salary
# # emp1.apply_raise()

# # print(emp1.full_name())
# # Employee.apply_raise()
# # # print(employee2.last)

# # We can run from the class name also
# # Employee.full_name(emp1)


class Food:
    percentage = 30
    def __init__(self, name, amount, location):
        self.name = name
        self.amount = amount
        self.location = location

    def discount(self):
        self.amount = self.amount - (self.amount * self.percentage / 100)

    @classmethod
    def set_percentage(cls, discount_percentage):
        cls.percentage = discount_percentage
    
    @classmethod
    def from_string(cls, food_string):
        name, amount, location = food_string.split(", ")
        return cls(name, int(amount), location)

    @staticmethod
    def is_discountable(day):
        if day == "Monday":
            return True
        else:
            return False   


# food0 = Food(name="Pizza", amount=10, location="Italy")
# print(food0.amount)
food1 = Food(name="Burger", amount=500, location="USA")
food2 = Food(name="Sushi", amount=1000, location="Japan")
# food1.discount()
# food1.percentage = 50
# Food.percentage = 40
# Food.set_percentage(100)
food1.set_percentage(50) ## this doesn't make much sense but it works because it's a class method and it changes the class variable percentage for all instances of the class

print(Food.is_discountable("Monday"))
print(food1.percentage)
print(food2.percentage)



## Using classmeothod as a backup plan for creating instances of the class

messag1 = "Pizza, 10, Italy"
messgae2 = "Burger, 500, USA"
messgae3 = "Sushi, 1000, Japan"

new_food1 = Food.from_string(messag1)
new_food2 = Food.from_string(messgae2)
new_food3 = Food.from_string(messgae3)

print(new_food3.__dict__)
print(new_food3.amount)


def repeat(n):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(n):
                func(*args, **kwargs)
        return wrapper
    return decorator



@repeat(4)
def say_hello():
    print("Hello")


print(say_hello())



