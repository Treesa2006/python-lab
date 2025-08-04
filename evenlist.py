list=[]
n=int(input("enter number of values"))
for i in range(n):
    a=int(input("enter values"))
    list.append(a)
    print("the orginal list:",list)
    newlist=[]
    for a in list:
        if(a%2==0):
            newlist.append(a)
print("the even list:",newlist)
