# list comprehension
from sqlalchemy import false


lst = [i for i in range(5)]

print(lst)
lst2= [i for i in lst]
print(lst2)

lst1 = [1,2]
lst3 = lst*2
print(lst3)

memory = [[false]*4 for _ in range(4)]
print(memory)

