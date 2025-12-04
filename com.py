# purchase_amount=float (input ("enter the purchase amount:"))
# mem=input("enter membership status (yes/no):")
# membership=mem.lower()
# if purchase_amount>1000:
#     if membership=="yes":
#         discount=0.2*purchase_amount
#         final_amount=purchase_amount-discount
#         print(f'the final amount after discount is :{final_amount}')
#     elif membership=="no":
#         discount=0.1*purchase_amount
#         final_amount=purchase_amount-discount
#         print(f'the final amount after discount is:{final_amount}')
#     else:
#         print(f"the final amount is :{purchase_amount }")


# Take three numbers and print the largest number.
# num1=int(input('enter first number:'))
# num2=int(input('enter second number:'))
# num3=int(input('enter third number:'))
# if (num1 >=num2)and (num1 >=num3):
#     print(f'{num1}is the largest number')
# elif (num2 >=num1)and (num2 >=num3):
#       print(f'{num2}is the largest number')
# else: 
#      print(f'{num2}is the largest number')

#question number 2.
# month_num = int(input("enter month number(1-12):"))
# months =[
#     "january","february","march","april","may","june","july","august","september","october","november","december"
# ]
# if 1<=month_num<=12:
#     print("month name:",months[month_num-1])
# else: 
#     print("invalid month number!")

#question number 3.
# a=int (input("enter value of a:"))
# b=int(input("enter value of b:"))
# if a==b:
#     print("both values are equal ,no need to swap")
# else: a,b=b,a
# print (f"after swapping , value of a:{a},value of b:{b}")

#question number 4.
# age=int (input("enter your age:"))
# membership=input("do you have a membership card? (yes/no):").strip().lower()
# if age<12:
#     ticket_price=0
#     print("ticket is free for children under 12.")
#     if 12<=age<=60:
#         if membership=='yes':  


#             ticket_price=150
#         else:
#             ticket_price=200
             
#question number 5. A utility company charges different rates based on electricity usage:
# If usage < 100 units then cost Rs 5 per unit
# If usage is between 100 to 300 units:
# First 100 units: Rs 5
#  Next units: Rs 8
# If usage is > 300 units:
#  First 100: Rs 5
#  Next 200: Rs 8
#  Remaining: Rs 10

usage =int(input("enter electricity usage in units:"))
if usage<100:
    cost=usage*5
    print(f"total cost is rs.{cost}")
elif 100<=usage<=300:
    cost=100*5+(usage-100)*8
    print(f"total cost is rs.{cost}")
else:
    cost=100*5+200*8+(usage-300)*10
    print(f"total cost is rs.{cost}")
