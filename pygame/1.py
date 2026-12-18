def factorial(n):
    if  n==1:
        return 1
    else:
        return n*factorial(n-1)
print(factorial(5))

def count_paths(m, n):
    if m==0 and n==0:
        return 1
    
    return count_paths(m-1, n)+count_paths(m, n-1)
print(count_paths(4, 3))