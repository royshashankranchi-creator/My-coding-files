
friends = ['John','Michael','Terry','Eric','Graham']
friends.insert(3,'terryg')
friends[2]= 'terryg'

print(friends)
friends.append('terryg')
print(friends[1])
print(len(friends))
print(friends.index('John'))
print(friends.count('Terry'))
friends.remove('terry')

friends.sort()
print(friends)
friends.sort(reverse=True)
print(friends)
friends.reverse()
print(friends)









