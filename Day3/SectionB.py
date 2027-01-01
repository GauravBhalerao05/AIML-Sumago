import numpy as np

# 6. Create a Diagonal Matrix
num1 = np.array([5, 10, 15, 20])
print("Original array: ", num1)
print("Diagonal array: \n", np.diag(num1))


# 7. Extract Diagonal Elements
num2 = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
print("\nOriginal array: \n", num2)
print("Diagonal elements: \n", np.diag(num2))


# 8. Array Slicing — Rows
num3 = np.array([
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],
    [13,14,15,16]
])
print("\nOriginal array: \n", num3)
print("First row: ", num3[0])
print("Last row: ", num3[len(num3)-1])
print("Second row: ", num3[1])
print("Third row: ", num3[2])


# 9. Array Slicing — Columns
print("\nFirst col: ", num3[:,0])
print("Last col: ", num3[:,len(num3)-1])
print("Second col: ", num3[:,1])
print("Third col: ", num3[:,2])


# 10. Array Slicing — Subarray
num3 = np.array([
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],
    [13,14,15,16]
])
print("\nMiddle subarray: \n", num3[1:3, 1:3])


# 11. Slicing with Steps
num4 = np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20])
print("\nOriginal array: ", num4)
print("Every second element: ", num4[1::2])
print("Reverse: ", num4[::-1])


# 12. Concatenate 1D Arrays
num5 = np.array([1, 2, 3])
num6 = np.array([4, 5, 6])
print("\nConcatenated array: ", np.concatenate((num5,num6)))


# 13. Concatenate 2D Arrays by Rows
num7 = np.array([[1, 2], [3, 4]])
num8 = np.array([[5, 6], [7, 8]])
print("\nAlong axis 0: \n", np.concatenate((num7,num8), axis=0))

# 14. Concatenate 2D Arrays by Columns
print("\nAlong axis 1: \n", np.concatenate((num7, num8), axis=1))


# 15. Split a 1D Array
num9 = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
print("\n", np.split(num9,3))