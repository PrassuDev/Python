print("ROLL NO :25331A05K2")
import numpy as np

arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])

print("Original Array:")
print(arr)

print("Element at [1, 2]:", arr[1, 2])
print("First Row:", arr[0])
print("Second Column:", arr[:, 1])

print("Array Addition:")
print(arr + 5)

print("Transpose:")
print(arr.T)
