import numpy as np

arr = np.array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])

print("Array:\n", arr)

sumrow = np.sum(arr, axis=1)
print("Sum of each row:", sumrow)

sumcol = np.sum(arr, axis=0)
print("Sum of each column:", sumcol)

flat_sorted = np.sort(arr.flatten())
second_max = flat_sorted[-2]
print("Second max:", second_max)
