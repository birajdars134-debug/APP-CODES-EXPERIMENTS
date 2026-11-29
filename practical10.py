import numpy as np

arr = np.arange(1, 11)

print("Original Array:")
print(arr)

print("\nArray Slicing:")
print(arr[2:7])

print("\nSum:", np.sum(arr))

print("Mean:", np.mean(arr))

print("Maximum:", np.max(arr))

print("Minimum:", np.min(arr))

print("\nBroadcasting (Adding 5):")

new_arr = arr + 5

print(new_arr)

print("\nMultiplication by 2:")

print(arr * 2)
