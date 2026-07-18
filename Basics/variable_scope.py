def fun1():
    #local scope 
    x = 1 
    #print(x)

    def fun2():
        #x = 2
        print(x)
    fun2()

fun1()
#global outside any function

x = 2
print(x)

#built in

from math import e

def func1():
    print(e)
#e=3
func1()