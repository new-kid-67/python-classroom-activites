# for i in range(3):
#     for j in range(1,11):
#         print(j,end="")
#     print()
word=input("enter word:  ")
letter=input("enter letter:  ")
count=0
for i in word:
    if i==letter:
        count=count+1
print("the number of time",letter,"is found is", count,"!")
    