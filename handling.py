# using try and except
try:
    number = int(input("Enter a number: "))
    print("The entered number is:", number)
          
#using value error
except ValueError as ex:
    print("Exception occurred:", ex)          