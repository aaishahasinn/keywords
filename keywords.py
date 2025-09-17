'''
def china(passport,ticket_no):
    passenger=passport + ticket_no
    return passenger
passenger=china('A23434', 'B57655')
print(passenger)
'''

#break
'''
a=input("enter a word: ").lower()
for i in a:
    if (i=='a'):
        print("a is found")
        break
else:
    print("a not found")
'''

#continue
'''
for i in range(9):
    if i==3:
        continue
    print(i)
'''

#pass
'''
for x in range(10):
    if x % 20 ==0:
        print("twist")

    elif x % 15 ==0:
        pass
    elif x % 5 ==0:
        print("fizz")
    elif x % 3 ==0:
        print("buzz")
    else:
        print(x)
'''

a=10
b=20

if (a<b):
    pass
else:
    print("b<a")