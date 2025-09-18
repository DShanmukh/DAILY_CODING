# def Frequency(s):
#   dictonary = {}
#   unseen_count = set() 
#   for i in s:
#     if i not in dictonary:
#       dictonary[i] = 1
#     else:
#       dictonary[i] += 1
#   for key , value in dictonary.items():
#     unseen_count.add(value)
#   print(len(unseen_count))
#   if len(unseen_count) <= 2:
#     return True
#   else:
#     return False 
# string = input()
# print(Frequency(string))
# arr = list(map(int,input().split()))
# n = int(input())
# p = []
# for i in range(len(arr)):
#   for  j in range(i+1,len(arr)+1):
#     if len(arr[i:j]) == n:
#       p.append(arr[i:j])
# print(p)
# n = int(input())
# lucky_numbers_count = 0
# while n != 0:
#     r = n % 10
#     if r == 4 or r == 7:
#         lucky_numbers_count += 1 
#     n = n // 10
# if lucky_numbers_count == 4 or lucky_numbers_count == 7:
#   print("YES")
# else:
#   print("NO")
# m = int(input())
# n = input()
# A_Count = 0
# D_Count = 0
# for i in n:
#   if i == 'A':
#     A_Count += 1
#   else:
#     D_Count += 1
# if A_Count > D_Count:
#   print("Anton")
# elif A_Count < D_Count:
#   print("Danik")
# else:
#   print("Friendship")
# n = int(input())
# m = input().lower()
# freq_arr = [0] * 26
# c = 0 
# for i in m:
#   freq_arr[ord(i) - 97] += 1
# for i in freq_arr:
#   if i == 0:
#     c += 1
# if c == 0:
#   print("YES")
# else:
#   print("NO")
# n = int(input())
# arr = list(map(int,input().split()))
# one_count = 0
# for i in arr:
#   if i == 1:
#     one_count += 1
# if one_count > 0:
#   print("HARD")
# else:
#   print("EASY")
n = list(map(int,input().split()))
l = []
for i in range(len(n)):
  for j in range(i,len(n)+1):
    l.append(n[i:j])
print(l)