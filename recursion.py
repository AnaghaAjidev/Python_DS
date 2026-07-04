# def fun(n):
#     print(n)
#     fun(n-1)    #calling a function inside another function 
#                 #we need decide a stopping condition, else infinity
# n=10
# fun(n)

# def fun(n):
#     if n == 0:  # Base case
#         return n
#     print(n)
#     fun(n-1)      # Recursive case
# n=10
# fun(n)

# def fun(n):
#     if n == 0:  
#         return 
#     fun(n-1)  
#     print(n) 
# n=5
# fun(n)

# def fun(n):
#     print(n)
#     if n == 2:
#         return 
#     fun(n-2) 
#     print(n)
# n=10
# fun(n)

# def fun(n,i):
#     print(i)
#     if n == i:
#         return 
#     fun(n,i+1) 
#     print(i)
# fun(5,1)

# def fun(n):
#     if n==0:
#         return 200
#     x=fun(n-1)
#     print(n)
#     return x
# n=5
# print(fun(n))

def fun(n, i):
    if i == n:
        return
    print(i)
    fun(n, i + 1)
    print(i)
fun(5, 1)