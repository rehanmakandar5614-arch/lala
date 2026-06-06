import sys
sys.setrecursionlimit
def factorial(n):
    if(n<0 or int(n)!=n):
        return "not defined"
    if(n==1 or n==0):
        return 1
    else:
        return n*factorial(n-1)
f=int(input("Enter the number:"))
print("factorial of a given number:",factorial(f))