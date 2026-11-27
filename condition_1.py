# # a=float(input("Enter a number: "))
# # if a>0:
# #     print("the number is positive")
# # elif a<0:
# #     print("the number is negative")
# # else:
# #     print("the number is zero") 


# # a=float(input("Enter whole sale price of the product: "))
# # B=float(input("Enter the retail price of the product: "))
# # if a<B:
# #     print("the product is profitable for",B-a)
# # elif a>B:
# #     print("why did you sell that for a loss of",a-B)
# # else:
# #     print("the product is sold at break even")

# weight=float(input("Enter your weight in kg: "))
# height=float(input("Enter your height in inches: "))
# new_height=height*0.0254
# BMI=weight/((new_height)**2)
# print("Your BMI is:",BMI)
# if BMI<18.5:
#     print("You are under weight")
# elif BMI>=18.5 and BMI<=24.9:
#     print("your are a normal person")
# elif BMI>=25 and BMI<=29.9:
#     print("you are overwieght")
# elif BMI>=30 and BMI<=34.9:
#     print("your FAT and Obese")
# else:
#     print("error you broke the scale")

english=float(input("your score for english, out by 20 "))
sci=float(input("your score for science, out of 20 "))
math=float(input("your score for math, out of 20 "))
total=english+sci+math
print(total)
t=(total/60)*100
print("your percent is",t)
