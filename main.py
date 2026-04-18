english = int(input("Enter English Marks"))
math = int(input("Enter Math Marks"))
science =  int(input("Enter Science Marks"))
islamiat =  int(input("Enter Islamiat Marks"))
physics =  int(input("Enter Urdu Marks"))
pakistan_Studies =  int(input("Enter Pakistan Studies Marks"))
urdu =  int(input("Enter Urdu Marks"))

total_input = english + math + science + islamiat + physics + pakistan_Studies + urdu;
marks = 700
obt = (total_input / marks)*100
print(total_input)

if obt >= 80 and obt <= 100:
    print(f"""
Your english number is:{english}
Your math number is: { math}
Your science number is: {science}
Your islamiat number is: {islamiat}
Your physics number is: {physics}
Your pakistan_Studies number is: {pakistan_Studies}
Your urdu number is: { urdu}
Your grade is: "A+"
Your percentage is: {obt}% 
Total number is {marks}
your total number is {total_input}""")
    
elif obt >= 70 and obt <= 80:
      print(f"""
Your english number is:{english}
Your math number is: { math}
Your science number is: {science}
Your islamiat number is: {islamiat}
Your physics number is: {physics}
Your pakistan_Studies number is: {pakistan_Studies}
Your urdu number is: { urdu}
Your grade is: "A"
Your percentage is: {obt}% 
Total number is {marks}
your total number is {total_input}""")

elif obt >= 60 and obt <= 70:
        print(f"""
Your english number is:{english}
Your math number is: { math}
Your science number is: {science}
Your islamiat number is: {islamiat}
Your physics number is: {physics}
Your pakistan_Studies number is: {pakistan_Studies}
Your urdu number is: { urdu}
Your grade is: "B"
Your percentage is: {obt}% 
Total number is {marks}
Your total number is {total_input}""")
    
elif obt >= 50 and obt <= 60:
        print(f"""
Your english number is:{english}
Your math number is: { math}
Your science number is: {science}
Your islamiat number is: {islamiat}
Your physics number is: {physics}
Your pakistan_Studies number is: {pakistan_Studies}
Your urdu number is: { urdu}
Your grade is: "B"
Your percentage is: {obt}% 
Total number is {marks}
your total number is {total_input}""")

else:
  print("you are fail\n",
        "your percentage is:", obt ,"%")