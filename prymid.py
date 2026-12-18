# n=int(input("enter the numbers of rows: "))
# for i in range(n):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()
# n=int(input("enter the numbers of rows: "))
# e=0
# for i in range(n):
#     for j in range(i+1):
#         e=e+1
#         print(e,end=" ")
#     print()
n=int(input("enter the numbers of rows: "))
for i in range(1,n+1):
    for j in range(n-i):
        print("",end=" ")
    for k in range(2*i-1):
        print("*",end="")
    print()
