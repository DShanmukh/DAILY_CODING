#smallest One
# array = list(map(int,input().split()))
# minimum = max(array)
# for i in array:
#   if i <= minimum:
#     minimum = i
# print(minimum)
# ----------------- Binary TO decimal ----------------------
# n = input()
# counter = 0
# decimal_sum = 0
# for i in range(len(n) - 1, -1,-1):
#   decimal_sum += (2 ** counter)
#   counter += 1
# print(decimal_sum)
# ------------------ decimal to Binary -------------------------
# n = int(input())
# l =[]
# while n != 0:
#   k = n % 2
#   l.append(k)
#   n = n // 2
# print("".join(map(str,l[::-1]))) 
# n = int(input())
# for i in range(1,n+1):
#   num = 1
#   for j in range(n,0,-1):
#     if j > i :
#       print(" ",end=" ")
#     else:
#       print(num,end=" ")
#       num += 1
#   print("")
# n = int(input())  
# for i in range(1,n+1): 
#   num = 1
#   for j in range(n,0,-1):
#     if j > i:
#       print(" ",end=" ")
#     else:
#       print(num,end=" ")
#       num += 1
#   for j in range(num-2,0,-1): 
#     print(j,end=" ")
#   print("")
#             1
#           1 2 1
#         1 2 3 2 1
# using different method
# write recursive function to print the pattern
#             1
#           1 2 1
#         1 2 3 2 1
#       1 2 3 4 3 2 1
# recursive function to print the ABOVE pattern
# def print_pattern(n, i=1):
#     if i > n:
#         return
#     # Print spaces
#     for j in range(n - i):
#         print(" ", end=" ")
#     # Print increasing numbers
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     # Print decreasing numbers
#     for j in range(i - 1, 0, -1):
#         print(j, end=" ")
#     print()
#     print_pattern(n, i + 1)

# n = int(input())
# print_pattern(n)
n = input().lower()
k = ""
for i in range(len(n)):
    for j in range(len(n[i])):
        if ord(n[i][j]) >= 97 and ord(n[i][j]) <= 122:
            k += n[i][j]
print(k)
