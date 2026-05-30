names = ['john ClEEse','Eric IDLE','michael']
names1 = ['graHam chapman', 'TERRY', 'terry jones']

msg = ' you are invited in party on saturday night ! '
names.extend(names1)

for index in range (2):
    names.append(input('enter name'))
for name in names :
    print(f'{name.title()}! {msg}')
