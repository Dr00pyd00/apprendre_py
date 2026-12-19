


# print(__file__)
# print(type(__file__))
# print(__name__)
# print(__doc__)
# print(__builtins__)

names = ['koko','kiki','kuku']
ages = [34,54,35,22,55,33]

for n in names: 
    print(n)

for i,n in enumerate(names, start=1):
    print(f'#{i} => {n}')

for (name,age) in zip(names,ages):
    print(f'{name} a {age} ans')

for i, (n,a) in enumerate(zip(names,ages)):
    print(f'#{i} => {n} avec {a} ans')
