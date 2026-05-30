csv = 'Eric,John,Michael,Terry,Graham:TerryG;Brian'
friends_list = ['Exercise: fill me with names']

cleaned_csv= csv.replace(';',',').replace(':',',')
friends_list=cleaned_csv.split(',')

print(friends_list)