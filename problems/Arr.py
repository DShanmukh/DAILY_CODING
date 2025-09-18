# def Sort(arr):
#   if len(arr) <= 1 :
#     return True
#   if(arr[0] <= arr[1]):
#     return Sort(arr[1:])
#   return False 
  
# arr=list(map(int,input().split()))
# print(Sort(arr))
# n = input()
# li = list(map(int,input().split()))
# k = []
# for i in range(len(li)):
#   for j in range(i+1,len(li)+1):
#     k = li[i:j]
#     print(k)
# nums = list(map(int,input().split()))
# n = len(nums)
# k = sum(set(nums))
# tot = (n*(n+1)) // 2
# diff = abs(tot - k)
# low = diff // 2
# high = low + 1
# if low in nums:
#   print(nums[0] + 1)
# while low in nums and high in nums:
#   high +=1
#   low -= 1
# print([low,high])
n = input()
i = 0
largest = -1
while i < len(n) - 2:
  if n[i] == n[i+1] == n[i+2]:
    print(n[i])
    i += 3
  else:
    i += 1
    