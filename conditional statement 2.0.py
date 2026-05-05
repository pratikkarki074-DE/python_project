firstname=input("Enter your first name: ")
if firstname==" ":
    print("First name cannot be empty.")
elif firstname.isalpha():
    print("First name is valid.")
else:
    print("First name must be letters only.")
lastname=input("Enter your last name: ")
if lastname==" ":
    print("Last name cannot be empty.")
elif lastname.isalpha():
    print("Last name is valid.")
else:
    print("Last name must be letters only.")

email=input("Enter your email: ")
if email .contains("@") and email.contains("."):
    print("Email is valid.")
else:  
    print("Email must contain '@' and '.'.")
reemail=input("Re-enter your email: ")
if reemail==email:
    print("Email addresses match.")
else: 
    print("Email addresses do not match.")  
password=input("Enter your password: ")
if len(password) >= 6: 
    print("Password is valid.")
else:    print("Password must be at least 6 characters long.")


##1
age = int(input("Enter age: "))
height = int(input("Enter height in cm: "))

if age >= 12 and height >= 140:
    print("You can ride the roller coaster.")
else:
    print("You cannot ride the roller coaster.")

####2
light = input("Enter light color: ").lower()

if light == "red":
    print("Stop")
elif light == "yellow":
    print("Get ready")
elif light == "green":
    print("Go")
else:
    print("Invalid color")

####3
num = int(input("Enter number (1-4): "))

if num == 1:
    print("Spring")
elif num == 2:
    print("Summer")
elif num == 3:
    print("Autumn")
elif num == 4:
    print("Winter")
else:
    print("Unknown")

####4

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":
    if password == "pass123":
        print("Login successful")
    else:
        print("Wrong password")
else:
    print("Wrong username")


    ######5

    age = int(input("Enter age: "))
income = int(input("Enter monthly income: "))
credit = int(input("Enter credit score: "))

if age < 21 or age > 60:
    print("Loan rejected: Age condition failed")
elif income < 30000:
    print("Loan rejected: Income condition failed")
elif credit < 700:
    print("Loan rejected: Credit score condition failed")
else:
    print("Loan approved")



    ######6

age = int(input("Enter age: "))
member = input("Are you a member? (yes/no): ").lower() 

if age < 12:
    price = 0
elif age <= 60:
    if member == "yes":
        price = 150
    else:
        price = 200
else:
    price = 100

print("Ticket price: Rs.", price)

#####7

salary = float(input("Enter salary: "))
years = int(input("Enter years of service: "))

if years > 5:
    bonus = salary * 0.05
    print("Bonus: Rs.", bonus)
else:
    print("No bonus")


####8
radius = float(input("Enter radius: "))
area = 3.1416 * radius * radius
print("Area of circle:", area)

####9

age = int(input("Enter age: "))
gender = input("Enter gender (M/F): ").upper()
days = int(input("Enter number of days worked: "))

wage_per_day = 0

if age >= 18 and age < 30:
    if gender == "M":
        wage_per_day = 700
    elif gender == "F":
        wage_per_day = 750
    else:
        print("Invalid gender")

elif age >= 30 and age <= 40:
    if gender == "M":
        wage_per_day = 800
    elif gender == "F":
        wage_per_day = 850
    else:
        print("Invalid gender")

else:
    print("Age not eligible")

if wage_per_day > 0:
    total_wage = wage_per_day * days
    print("Total wage:", total_wage)



    #####10
    num = int(input("Enter a number: "))    
if num % 3== 0 and num % 5 == 0:
    print("FizzBuzz")
elif num % 3 == 0:
    print("Fizz")
elif num % 5 == 0:
    print("Buzz")       
else:
    print(num)

