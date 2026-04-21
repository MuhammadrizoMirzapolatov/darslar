age = input("Yoshingiz: ")
if age.isdigit():
    age = int (age)
    if age > 7 and age < 17:
        print('Maktabga boradi')
    elif age > 17 and age<35:
        print('unversitetga boradi')
    elif 35 < age < 60:     #age > 35 and 60> age:
        print('Ishga boradi')
    elif age > 60:
        print('Nafaqada')
    else:
        print("Bog'chaga boradi")
else:
    print('Yoshingizni raqamlarda KIRITING')
#
son = int(input("SOn: "))
print("Juft") if son%2==0 else print("Toq")