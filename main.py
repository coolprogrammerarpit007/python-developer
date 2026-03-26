# user_name = input("Enter Your NAME: ").capitalize()

# print("********************** // ********************")
# print(f"Hello, {user_name}! It is nice to meet you ")
# print("********************** // ********************")

# #  All entities in python are objects and objects are instance of class.

# print("Arpit")
# print(10)
# print(True)
# print(["Apple","Banana","Papaya","Orange"])

# employee = {
#     'name':"Arpit Mishra",
#     'age':27,
#     'profession':"Software Engineer",
#     'friends':["Avinash","Priyanshu","Rajesh"]
# }


# print(employee)


def greeting_user(username) -> str:
    return f"Hello, {username.capitalize()} Nice to meet you!"


user_name = input("Enter Your Name: ")
user_greeting = greeting_user(user_name)
print(user_greeting)



def add_numbers(num1,num2) -> int:
    return num1 + num2


number1 = int(input("Enter Number: "))
number2 = int(input("Enter Number: "))

result = add_numbers(number1,number2)
print(f"Sum of {number1} and {number2} is: {result}")


user_favourite_number = input("Enter your favorite number: ")
print(f"My favorite number is: {user_favourite_number}")