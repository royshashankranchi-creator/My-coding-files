
def enigma():
    keys = "abcdefghijklmnopqrstuvwxyz"
    values = keys[-1] + keys[0 : -1]

    dict_e = dict(zip(keys,values))
    dict_d = dict(zip(values,keys))

    msg = input("enter your secret message")
    mode = input("enter if u want to encrypt(e) or decrypt(d)")

    if mode.lower() == 'e':
        new_msg = ''.join([dict_e[letter]for letter in msg.lower()])
    else :
        new_msg = ''.join([dict_d[letter]for letter in msg.lower()])

    return new_msg.capitalize()  

print(enigma())          