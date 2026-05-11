a = 0
b = 1
show = 0
n = int(input("Enter the number of terms: "))
print("Fibonacci Series:", end=" ")
if n >= 2:
    print(a, end=" ")
    print(b, end=" ")
    i = 2
    while i < n:
        show = a + b
        a = b
        b = show
        i += 1
        print(show, end=" ")
elif n == 1:
    print(a, end=" ")
else:
    print("\nPlease enter a valid positive number greater than 0.")

def fibonnaci_recurcive(n):
    if (n<=1):
        return n
    else:
        return fibonnaci_recurcive(n-1)+fibonnaci_recurcive(n-2)
n_terms=int(input("please enter  Number"))
if n_terms <0:
    print("please enter positive number")
else:
    print("The fibonnaci series is:")
    for i in range(n_terms):
        print(fibonnaci_recurcive(i),end=" ")
 
