# n=int(input())
# j=int(n)
# rev=0
# rev1=0
# while(j!=0):
#     r=j%10
#     rev=rev*10+r
#     j=j//10
# k=rev**2
# while k!=0:
#     r1=k%10
#     rev1=rev1*10+r1
#     k=k//10
# if((n**2)==rev1):
#     print("True")
# else:
#     print("False")
#A city consists of many families living in different
# houses. A family lives in the same house. Each
# house has a tree-like structure with rooms
# represented as nodes and connections (doors) as
# edges. There are a total of n people in the city,
# labeled from 1 to n, and each person occupies one
# room.

# Infosys SP Upgrade Program 3 >1: Question 1

# You are given for each member i, the farthest
# relative a¡ in the same house. If in this tree shaped
# house, multiple members are farthest, the one with
# smallest label among those is chosen. In other
# words, if there is a tie between multiple farthest
# relatives then you need to choose the smallest
# label among them.

# Find the total number of families or in other
# words houses in the city.

# Input Format

# The first line contains an integer, n, denoting the
# number of elements in a.

# Each line i of the n subsequent lines (where 0 ≤ i < n)
# contains an integer describing a[i].
# code this in python
# output 
# The first line contains an integer, m, denoting the
# number of families in the city.
# code this in python
# output
# The second line contains m integers, denoting the
# families in the city. The families should be sorted
#MOD = 10**9 + 7

# def get_ans(n, m, k, b):
#     if n == 0 or m == 0:
#         return 0

#     total_color = [0] * m
#     for i in range(n):
#         for j in range(m):
#             total_color[j] += b[i][j]
    
#     total_all = sum(total_color)

#     F = 0
#     for c in range(m):
#         from_city = b[0][c]
#         if from_city > 0:
#             other_colors = total_all - total_color[c]
#             F = (F + from_city * other_colors) % MOD

#     return pow(F, k, MOD)
# code this in python

# input
# The first line contains an integer, n, denoting the
# number of elements in a.
# The second line contains an integer, m, denoting the
# number of colors.
# The third line contains an integer, k, denoting the
# number of colors to be chosen.
# The fourth line contains n integers, denoting the
# colors of the elements in a.
# The fifth line contains n integers, denoting the
# colors of the elements in b.
# The sixth line contains n integers, denoting the
# colors of the elements in c.
# start coding

# n = int(input())  
# m = int(input())
# k = int(input())
# a = list(map(int, input().split()))
# b = list(map(int, input().split()))
# c = list(map(int, input().split()))
# d = list(map(int, input().split()))
# e = list(map(int, input().split()))
# f = list(map(int, input().split()))
# g = list(map(int, input().split()))
# write only logic of the code
# def get_ans(n, m, k, b):
#     if n == 0 or m == 0:
#         return 0
# continue

#     total_color = [0] * m
#     for i in range(n):
#         for j in range(m):
#             total_color[j] += b[i][j]
# dont stop
# continue
# continue
#     total_all = sum(total_color)
#     F = 0
# continue
#     for c in range(m):
#         from_city = b[0][c]
#         if from_city > 0:
#             other_colors = total_all - total_color[c]
#             F = (F + from_city * other_colors) % MOD
#     return pow(F, k, MOD)
# code this in python
# def reversal(num):
#     if num <= 9:
#         return True
#     temp = num
#     if temp % 10 == 0:
#         return False
#     else:
#         rev  = 0
#         while temp != 0:
#             r = temp % 10
#             rev =  rev * 10 + r
#             temp //= 10
#     return rev
# n = int(input())
# k = reversal(n)
# if reversal(k) == n:
#     print("True")
# else:
#     print("False")
# arr = list(map(int,input().split()))
# max_sum = float('-inf')
# for i in range(len(arr)):
#     current_sum = 0
#     for j in range(i,len(arr)):
#         current_sum += arr[j]
#         if max_sum < current_sum:
#             max_sum = current_sum
# print(max_sum)
# arr1 = list(map(int,input().split()))
# arr2 = list(map(int,input().split()))
# same = set()
# for i in range(len(arr1)):
#     for j in range(len(arr2)):
#         if arr1[i] == arr2[j]:
#             same.add(arr1[i])
# print(same)
# def Frequency_cal(str):
#     freq = [0] * 26
#     for i in str:
#         freq[int(ord(i)) - 97] += 1
#     return freq  
# str1 = input()
# str2 = input()
# if(Frequency_cal(str1) == Frequency_cal(str2)):
#     print("True")
# else:
#     print("False")
# n = int(input())
# stack = [0,1]
# for i in range(2,n+1):
#     stack.append(stack[-1]+stack[-2])
# print(stack)
# n = int(input())
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print(" ")
# l = list(map(int, input().split()))
# length = l[0]
# values = l[1:]
# current_sum = 0

# mean = sum(values) // length
# print(mean)

# for i in values:
#     current_sum += float((i - mean) ** 2)
#     print(current_sum)
# stan = (current_sum / length) ** 0.5
# print(round(stan, 2))
# l = list(map(int,input().split()))
# product = 1
# res = []
# for i in range(len(l)):
#     product = 1
#     for j in range(len(l)):
#         if i != j:
#             product *= l[j]
#     res.append(product)
# print(res)
# n = int(input())
# l = list(map(int,input().split()))
# l1 = [0] * n
# c = 0
# for i in range(len(l)):
#     if l[i] != 0:
#        l1[c] = l[i]
#        c += 1
# while c < len(l):
#     l1.append(0)
#     c += 1
# print(l1)
# def Isprime(n):
#     if n <= 1:
#         return False
#     for i in range(2,int(n**0.5)+1):
#         if n % i == 0:
#             return False
#     return True
# m , n = map(int,input().split())
# l = []
# number = 0
# while len(l) < m + n:
#     if Isprime(number) == True:
#         l.append(number)
#     number += 1
# print(sum(l[m-1::]))
# def Is_prime(n):
#     if n <= 1:
#         return False
#     for i in range(2,int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
# def Upto_simgle(n):
#     sum = 0
#     while n != 0:
#         r = n % 10
#         sum += r
#         n //= 10 
#     return sum
# n = int(input())
# l = []
# number = 1
# while len(l) < n:
#     if Is_prime(number) == True:
#         l.append(number)
#     number += 1
# k = l[-1]
# while k > 9:
#     k = Upto_simgle(k)
# print(k*l[-1])
n = input()
k = []
c = 0
for i in range(len(n)):
    for j in range(i+1,len(n)+1):
        k = int(n[i:j])
        print(k)
print(c)

        



