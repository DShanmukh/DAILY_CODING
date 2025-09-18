# n = int(input())
# for i in range(n):
#   for j in range(i+1):
#     print("*",end=" ")
#   print()
# * 
# * *
# * * *
# * * * *
# * * * * *
# for i in range(1,n+1):
#   for j in range(i):
#     print(i,end=" ")
#   print("")
# 1
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5
# for i in range(n,0,-1):
#   for j in range(i):
#     print(i,end=" ")
#   print("")
# 5 5 5 5 5
# 4 4 4 4
# 3 3 3
# 2 2
# 1
# for i in range(1,n+1):
#   for j in range(1,i+1):
#     print(j,end=" ")
#   print("")
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
# for i in range(1,n+1):
#   num = 1 
#   for j in range(n,0,-1):
#     if j > i :
#       print(" ",end=" ")
#     else:
#       print(num,end=" ")
#       num += 1
#   print("")
#         1
#       1 2
#     1 2 3
#   1 2 3 4
# 1 2 3 4 5
# for i in range(1,n+1):
#   for j in range(i,0,-1):
#     print(j,end=" ")
#   print(" ")
# 1  
# 2 1
# 3 2 1
# 4 3 2 1
# 5 4 3 2 1
# unique subsequence palindromic string
# def is_palindrome(s):
#     return s == s[::-1]
# def unique_subsequences(s):
#     n = len(s)  
#     subsequences = set()
#     for i in range(n):
#         for j in range(i + 1, n + 1):
#             sub = s[i:j]
#             if is_palindrome(sub):
#                 subsequences.add(sub)
#     return subsequences
# s = "ababa"
# print(unique_subsequences(s))
# arr = list(map(int, input().split()))
# target = int(input())
# i = 0
# j = i + 1
# while j < len(arr):
#   if arr[i] + arr[j] == target:
#     print(i+1,j+1)
#   if arr[i] + arr[j] < target:
#     j += 1
#   else: 
#     i += 1
#     j = i + 1
# arr = list(map(int,input().split()))
# target = int(input())
# k = 0
# for i in range(len(arr)):
#   if arr[i] < target:
#     k = i
# if k == 0:
#   print(-1)
# else:
#   print(k)
# def is_prime(n):
#   if n == 0 or n == 1:
#     return False
#   for i in range(2,int(n**0.5)+1):
#     if n % i == 0:
#       return False
#   return True
# n = int(input())
# m = int(input())
# l = []
# pr = 2
# while len(l) < m + n:
#   if is_prime(pr):
#     l.append(pr)
#     pr += 1
#   else:
#     pr += 1
# print(sum(l[m-1::]))
# import math
# n = int(input())
# l = list(map(int,input().split()))
# mean = sum(l) // n
# num = 0
# for i in range(n):
#   num += (l[i] - mean) ** 2
# print(math.sqrt(num / (n -1)))
# n = list(map(int,input().split()))
# target = int(input())
# left = 0
# right = len(n) - 1
# mid = 0
# while left <= right:
#   mid = (left + right) // 2
#   if n[mid] == target:
#     print(mid + 1)
#     break
#   elif n[mid] < target:
#     left = mid + 1
#   else:
#     right = mid - 1
# print(mid)
# n = [1,2,38,39,40,41,42,43,48,66,67,68,69,80,81,84]
# number = 1
# while number <= 88:
#   if number not in n:
#     print(number,end=" ")
#   number += 1
#fibonacci series
def fibonacci(n):
  if n <= 1:
    return n
  else:
    return fibonacci(n-1) + fibonacci(n-2)
n = int(input("Enter the number of terms: ")) 
print(fibonacci(n))
# prime number using seieve of eratosthenes
# code to find prime numbers using the Sieve of Eratosthenes algorithm

def sieve_of_eratosthenes(n):
  primes = [True] * (n + 1)  # Create a boolean array "primes[0..n]" and initialize all entries as true.
  p = 2
  while (p * p <= n):  # While p^2 is less than or equal to n
      if (primes[p] == True):  # If primes[p] is still true, then it is a prime number
          for i in range(p * p, n + 1, p):  # Mark all multiples of p as false (not prime)
              primes[i] = False
      p += 1
  prime_numbers = [p for p in range(2, n + 1) if primes[p]]  # Collect all prime numbers
  return prime_numbers
#Pusedo code answer for the given below problem 
# For input a = 5 & b = 5.
#   function (input a, input b)
#   If (a < b)
#   return function (b, a)
#   elseif (b != 0)
#   return (a * function (a, b - 1))
#   else
#   return 0

#   end function
# # answer for this
# initialize char c
# set c= a
# print "%d",a
