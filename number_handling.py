try:
    num1, num2 = eval(input("Enter two numbers seperated by comma: "))
    result = num1 / num2
    print("The result of division is:", result)

except ZeroDivisionError:
    print("Division by zero is an error!")

except SyntaxError:
    print("Comma is missing . Enter the two numbers like this: 10, 20")

except:
    print("Wrong input!")    