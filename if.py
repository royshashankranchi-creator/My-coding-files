# Create a calculator which handles +,-,*,/ and outputs answer based on the mode/ operator used
# Hint: use 3 separate inputs 
# Bonus: Extend functionality with extra mode so it also does celsius to fahrenheit conversion
# formula is: temp in C*9/5 + 32 = temp in f

num_1 =float(input('write first num'))
num_2 =float(input('write second num'))
operator_is = input('ask the operator(+,-,*,/) or f for fahreinheit to celsius conversions')


if operator_is == '+' :
   print(f"sum is : {num_1  + num_2}")
elif operator_is == '-' :
   print(f"difference is : {num_1 - num_2}")
elif operator_is == '*' :
   print(f"product is : {num_1 * num_2}")           
elif operator_is == '/' : 
    if num_2 == 0:
        print("⚠️ Error: Division by zero is not allowed.")
    else:
        print(f"Division is: {num_1 / num_2}")
elif operator_is == 'f' :
   print(f"{num_1}celsius is {(num_1 * 9/5) + 32} fahreinheit") 
   
          
else :
   print("invalid operator")

    


