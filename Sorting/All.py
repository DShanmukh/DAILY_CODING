# ------------------------- Bubble Sort -------------------------------------
# def Bubble_sort(n, arr):
#   for i in range(len(arr) - 1):
#     swapped = False
#     for j in range(len(arr) - i - 1):
#       if arr[j] > arr[j + 1]:
#         arr[j] , arr[j+1] = arr[j + 1] , arr[j]
#         swapped  = True
#     if not swapped:
#       break
#   return arr
# n = int(input())
# arr = list(map(int,input().split()))
# print(Bubble_sort(n,arr))
# ----------------------------- Selection Sort -------------------------------
# n = int(input())
# arr = list(map(int,input().split()))
# for i in range(len(arr)):
#   min_index = i
#   for j in range(i + 1,len(arr)):
#     if arr[j] < arr[min_index]:
#       min_index = j
#   arr[i] , arr[min_index] = arr[min_index] , arr[i]
# print(arr)
# n = int(input())
# arr = list(map(int,input().split()))
# for i in range(len(arr)):
#   swapped = False
#   for j in range(len(arr) - i - 1):
#     if arr[j] > arr[j+1]:
#       arr[j],arr[j+1] = arr[j+1],arr[j]
#       swapped = True
#   if not swapped:
#     break
# print(arr)
# n = input()
# m = input()
# k = int(n) * int(m)
# print(k)
n = int(input())
if (n - 1) % 10 != 0:
    print(n-1,n-(n-1))
else:
    print(n-2,n-(n-2))