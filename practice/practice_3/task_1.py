import numpy as np

n = 10;
arr = np.random.randint(10,100, size = n)

(arr.size)
(arr.ndim)
(arr.shape)
(arr.dtype)

arr[0]
arr[-1]
arr[::3]
b = arr.copy()
b[::2] = 0
print(b)

print(arr[arr > 50]) #1
print(arr[(arr >= 30) & (arr <= 70)]) #2

#3
arr_copy = arr.copy() 
arr_copy[arr_copy % 3 == 0] = -1
print(arr_copy)

#4
print(np.sum(arr > arr.mean()))

print(arr.max())
print(arr.min())

print(np.max(arr))
print(np.min(arr))

print(arr.argmax())   # индекс максимального элемента
print(arr.argmin())   # индекс минимального элемента

arr.sum(), arr.mean(), np.median(arr)

arr.std()