import numpy as np


# 1. Check Array Dimensions
num = np.array([10,20,30,40,50])
print("array: ", num)
print("Dimensions: ", num.ndim)
print("Shape: ", num.shape)


# 2. Create 2D and 3D Arrays
num1 = np.array([
    [10,20,30],
    [40,50,60]
])
print("\n2d array:")
print(num1, "\nDimensions: ", num1.ndim)

num2 = np.array([
    [
        [1,2,3],
        [2,3,4]
    ],
    [
        [10,20,30],
        [20,30,40]
    ]
])
print("3d array:")
print(num2, "\nDimensions: ", num2.ndim)


# 3. Reshape a 1D Array
num3 = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
print("\nOriginal array: ", num3)
print("Reshaped array: \n", num3.reshape(3,4))


# 4. Reshape into Different Shapes
num4 = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
print("\nReshaped to 2,6: \n", num4.reshape(2,6))
print("Reshaped to 4,3: \n", num4.reshape(4,3))


# 5. Flatten an Array
num5 = np.array([[1, 2, 3], [4, 5, 6]])
print("\nOriginal array: \n", num5)
print("Flattened array: \n", num5.flatten())