#6
class LibraryBook:
    def __init__(self, title, is_available):
        self.title = title
        self.is_available = is_available

    def borrow(self):
        if self.is_available:
            self.is_available = False
            print("Kitob olindi")
        else:
            print("Band")

    def return_book(self):
        self.is_available = True
        print("Kitob qaytarildi")



book = LibraryBook("Python asoslari", True)

book.borrow()
book.borrow()
book.return_book()
book.borrow()


#7
class FoodOrder:
    def __init__(self, food, price, is_delivered):
        self.food = food
        self.price = price
        self.is_delivered = is_delivered

    def deliver(self):
        print(f"Buyurtma yetkazildi")

    def status(self):
        print(f"Hali yetkazilmadi")

f1 = FoodOrder("Shashlik", 20000, "dfghjk")
f1.deliver()

f1.status()


#8
class UserLogin:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, input_password):
        if input_password == self.password:
            print("Xush kelibsiz")
        else:
            print("Parol xato")


user = UserLogin("Ali", "12345")

user.login("12345")
user.login("11111")


#9
class PhoneBattery:
    def __init__(self, percent):
        self.percent = percent

    def use(self, amount):
        print(f"Batareya: {amount}")

    def charge(self):
        if self.percent <= 0:
            print(f"Quvvat tugadi")


p1 = PhoneBattery(0)
p1.use(0)

p1.charge()


#10
class CinemaTicket:
    def __init__(self, movie, price, is_booked):
        self.movie = movie
        self.price = price
        self.is_booked = is_booked

    def book(self):
        print("Chipta band qilindi")

    def cacel(self):
        print(f"Allaqachon band")


c1 = CinemaTicket("Titanic", "dsdcxs", "dscs")
c1.book()
c1.cacel()


#11
class EmployeeSalary:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def increase(self, percent):
        self.salary += self.salary * percent / 100

    def show_salary(self):
        print(f"Yangi oylik: {int(self.salary)}$")



emp = EmployeeSalary("Ali", 1000)

emp.increase(20)
emp.show_salary()
