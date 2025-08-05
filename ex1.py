a = input('enter a name:')
r_str=""
for i in a:
    r_str = i+r_str
if a == r_str:
    print('palindrome')
else:
    print('Not a palindrome')