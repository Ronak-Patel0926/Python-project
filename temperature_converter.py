# temperature converter using user inputs and conditions

temp1 = int(input("Enter the temperature :"))
unit = input("Enter the unit of the given temperature :").lower()
final = input("Enter the unit in which you want the temperature to get converted :").lower()

if unit == 'celsius' and final == 'kelvin':
    print("The Final temperature after convertion is :", temp1 + 273.15)
elif unit == 'celsius' and final == 'fahrenheit':
    print("The Final temperature after convertion is :", (temp1 * 9/5)+32)
elif unit == 'fahrenheit' and final == 'kelvin':
    print("The Final temperature after convertion is :", (temp1 - 32)*(5/9)+ 273.15)
elif unit == 'fahrenheit' and final == 'celsius':
    print("THe Final temperature after convertion is :", (temp1 - 32)*5/9)
elif unit == 'kelvin' and final == 'fahrenheit':
    print("THe Final temperature after convertion is :", (temp1 -273.15)*(9/5)+32)
elif unit == 'kelvin' and final == 'celsius':
    print("THe Final temperature after convertion is :", (temp1 - 273.15))
else:
    print("Invalid input ! please enter valid input")





