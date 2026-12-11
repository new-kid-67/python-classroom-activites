num=int(input("enter a number"))
co=len(str(num))
sum=0
temp=num
while temp>0:
    digt=temp%10
    sum=sum+digt**co
    temp=temp//10
if sum==num:
    print("it is a armstrong number")
else:
    print("not a armstrong number")
    