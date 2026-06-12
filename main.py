# age =19
# height = 5.3
# number = 5
# price = "4000000"

# print(age)
# print(height)
# print(number)
# print(price)

# name = "sophiya"
# hobby = "baking, painting"
# is_student = True
# like_programming = True

# print(name)
# print(hobby)
# print(is_student)
# print(like_programming)

# name = input("Enter your name: ")
# print(name)
# age = input("Enter your age: ")
# print(age)
# height = float(input("Enter your height: "))
# print(height)

# price = 50
# print (price)
# price += 5
# print (price)
# price -= 10
# print (price)
# price *=2
# print (price)
# age =19
# citizenship = "valid"
# age >=19
# print (citizenship)
# a = int(input("Enter your first number"))
# b = int(input("Enter your second number"))

# print("Press 1 for addition")
# print("Press 2 for subtraction")
# print("Press 3 for multiplication")
# print("Press 4 for division")

# response = int(input("Enter your response"))

# if response ==1:
#     print(a+b)
# elif response ==2:
#     print(a-b)
# elif response ==3:
#     print(a*b)
# elif response ==4:
#     print(a/b)
    
# print("sophiya/khadka")
# print("name/tage/nsophiya/t19")
# print("i said / hello")

# # name="sophiya"
# # city="kathmandu"
# # print("my name is " + name + " and i live in " + city)
# # word = "deer"
# # print (word[0])
# # print (word[1])
# # print (word[2])
# # print (word[3])

# word = "hello"
# last = word[-1]
# print(last)

# word = "programming"
# print(word[1:5])

# word = "programming"
# print(word[-3:])

# word = "python"
# print(word[-5:-1])
# text = "hello world"
# position = text.find("world")
# print(position)
# text = "hello world"
# count = text.count("o")
# print(count)

# age = 19
# if age >= 18:
#     print("You are an adult.")
# else:
#     print("You are a minor
# age = 19
# mark = 85

# if age >= 18 and mark >= 80:
#     print("You are eligible for the scholarship.")

# mark = 75
# if mark >= 80:
#     print("a grade")
    
# elif mark >= 70:
#     print("b grade")
# elif mark >= 60:
#         print("c grade")
# else:
#         print("fail")


sleep_hours = int(input("Enter the number of hours you sleep: "))
if sleep_hours >= 7:
    print("stressed")
elif sleep_hours >= 5:
    print("tired")
elif sleep_hours >= 3:
    print("exhausted")
else:
    print("norml")

health = int(input("Enter your health level (1-10): "))
if health >= 70:
    print("healthy")
elif health >=30:
    print("injured")
elif health < 30:
    print("critical")
elif health < 10:
    print("game over")

age = int(input("Enter age: "))
matinee_show = input("Matinee show? (yes/no): ").lower() == "yes"
evening_show = input("Evening show? (yes/no): ").lower() == "yes"

if age <= 12:
    print("50% discount")
elif age >= 65:
    print("30% discount")
else:
    print("no discount")

if matinee_show:
    print("$2 discount")
elif evening_show:
    print("no discount")
else:
    print("no discount")


weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))
bmi = weight / (height ** 2)
print("Your BMI is:", bmi)
if bmi < 18.5:
    print("Underweight")    
elif bmi < 25:
    print("Normal weight")
elif bmi < 30:
    print("Overweight")
elif bmi >= 30:
    print("Obese")

username = "admin"
password = "password123"
code = "123"
a=input("Enter username: ")
b=input("Enter password: ")
c=input("Enter code: ")
if a == username and b == password and c == code:
    print("Access granted")
else:
    print("Access denied")




    