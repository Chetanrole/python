x=int(input("Enter your age"))
if(x<=13):
    print("the age is of a child")
elif(13<x<=19):
    print("The age is of a teeneger")
elif(20<=x<=59):
    print("The age is of a adult")
elif(x>=60):
    print("senior citizen")
else:
    print("invalid age")                