# cheking the time consumption between list and set
from timeit import timeit
mylist = [12,12,3,3,2,23,1,2,5,1,2,9,1]
myset = {12,12,3,3,2,23,1,2,5,1,2,9,1}
mytuple = (12,12,3,3,2,23,1,2,5,1,2,9,1)
x = 5

print(timeit(lambda: x in mylist, number = 1))
print(timeit(lambda: x in myset, number = 1))
print(timeit(lambda: x in mytuple, number = 1))

