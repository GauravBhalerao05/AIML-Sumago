import numpy as np

# 1. Create a NumPy array
arr = np.array([10,20,30,40,50])
print("array: ", arr)
print("data type: ", arr.dtype)
print("dimenstion: ", arr.ndim)

# 2. Create a 2D array
arr2 = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
print("\n2d array: \n", arr2)
print("size: ", arr2.size)
print("shape: ", arr2.shape)

# 3. Vertical stacking – vstack()
arr3 = np.array([[10,20],[30,40]])
arr4 = np.array([[50,60],[70,80]])
print("\narray1: \n", arr3)
print("array2: \n", arr4)
print("vertical stacking: \n", np.vstack((arr3, arr4)))

# 4. Horizontal stacking – hstack()
print("horizontal stacking: \n", np.hstack((arr3, arr4)))

# 5. Statistical functions – sum and mean
arr5 = np.array([12, 18, 20, 25, 30])
print("array: ", arr5)
print("total sum: ", arr5.sum())
print("average: ", arr5.mean())

# 6. Statistical functions – median and standard deviation
arr6 = np.array([5, 10, 15, 20, 25])
print("\narray: ", arr6)
print("median: ", arr6.mean())
print("minimum val: ", arr6.min())
print("maximum val: ", arr6.max())
print("standard deviation: ", arr6.std())

# 7. NumPy array functions
arr7 = np.array([8, 3, 6, 1, 9, 2])
print("\narray: ", arr7)
print("Ascending order: ", np.sort(arr7))
print("unique values: ", np.unique(arr7))
print("reshaping: \n", arr7.reshape(2,3))

# 8. Indexing and filtering in NumPy
arr8 = np.array([1,2,3,4,5,6,7,8,9,10])
print("\nArray: ", arr8)
print("even no.: ", arr8[arr8%2 == 0])
temp = np.where(arr8>5)
print("values greater than 5: ", arr8[temp])