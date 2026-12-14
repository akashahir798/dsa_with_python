n=1234
num = n
result = 0
while num > 0:
    digit  = num % 10
    result = result * 10 + digit
    num = num // 10
if n == result: 
    print("The number is a palindrome.")

