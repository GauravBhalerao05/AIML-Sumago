import numpy as np


# 16. Split a 2D Array by Rows
num1 = np.array([
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],
    [13,14,15,16]
])
print("Split along 0 axis: \n", np.split(num1, 2, axis=0))


# 17. Split a 2D Array by Columns
print("\nSplit along 0 axis: \n", np.split(num1, 2, axis=1))


# 18. Reshape and Flatten Challenge
num2 = np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18])
print("\nBefore reshape: ", num2)
print("After reshape: \n", num2.reshape(3,6));
print("After flatten: ", num2.flatten())


# 19. Student Marks Matrix
num3 = np.array([
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],
    [13,14,15,16]
])
print("\nStudent's marks: \n", num3)
print("Student 1 marks: ", num3[0,:])
print("Student 2 marks: ", num3[1,:])
print("Student 3 marks: ", num3[2,:])
print("Student 4 marks: ", num3[3,:])
print("First subject marks: ", num3[:,0])