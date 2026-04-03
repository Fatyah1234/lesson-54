def swap1(a,b):
    a=a^b
    b=a^b
    a=a^b
    print("after swapping: a=",a,"b=",b)
def swap2(a,b):
    a=(a&b)+(a | b)
    b=a+(~b)+1
    a=a+(~b)+1
    print("after swapping: a=",a,"b=",b)
swap1(23,35)
swap2(35,67)
