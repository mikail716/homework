# def make_absolute(num1):
#
#     if num1 < 0:
#         return num1 * (-1)
#     elif num1 > 0:
#         return num1
#
#
#
# print (make_absolute(int(input())))

def calculate(num1,oper,num2):

    if oper == '-':
        return num1 - num2
    elif oper == '+':
        return num1 + num2
    elif oper == '/':
        return num1 / num2
    elif oper == '*':
        return num1 * num2
num1 = int(input())
oper = input()
num2 = int(input())




print(calculate(num1,oper,num2))