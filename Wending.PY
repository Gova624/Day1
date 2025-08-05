amount = int(input('insert amount 10 or 20:'))
if amount == 10:
    print('chips')
elif amount == 20:
    brand = input("m, c, w:")
    if brand == 'm':
        print('maaza')
    elif brand == 'c':
        print('coke')
    elif brand == 'w':
        print('water')
    else:
        print('Invalid card')
else:
    print('Invalid card')

print('Thankyou!')
        

