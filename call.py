#📱 Phone Number Formatter
#
# 1. Ask the user to enter a U.S. phone number in **any format**.
# 2. Use .strip() to remove any leading/trailing spaces.
# 3. Replace common separators (-, (, ), .) with spaces.
# 4. Use .split() to break into chunks, then .join() to merge the digits.
# 5. Check if the cleaned number has **exactly 10 digits**.
# 6. If yes, format it like this: (123) 456-7890
# 7. If not, print an error message: "Please enter exactly 10 digits."




phone_num = input("enter phone num ")
cleaned_num = phone_num.strip()

for ch in [ "-","(,)","."] :
    cleaned_num = cleaned_num.replace("ch"," ")
parts = cleaned_num.split()    
digits = "".join(parts)

if len(digits) == 10 :
    start = digits[0:3]
    middle = digits[3:6]
    end = digits[6:]

    print(f'formatted num is : {start} {middle}-{end}')

else:
    print("error : input ten num")    
