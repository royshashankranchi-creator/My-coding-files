def num_days(month) :

   if month == 'jan' or month == 'mar' or month == 'may' or month == 'july' or month == 'aug' or month == 'oct' or month == 'dec' :
    print(f"num of days in {month} is 31")
   elif month == 'april' or month == 'june' or month == 'sept' or month == 'nov' :
    print(f"num of days in {month} is 30") 
   elif month == 'feb' :
    print(f"num of days in {month}is 28") 

num_days('oct')         

 
