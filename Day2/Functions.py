print("\nTask 4: Function Without Parameters")
def welcome():
    print("Hello")
welcome()
welcome()
welcome()


print("\nTask 5: Parameters and Arguments")
def student_info(name, course):
    print(name, " is learning ", course)
student_info("gaurav", "python")
student_info("nachi", "ai")
student_info("tejas", "dbms")


print("\nTask 6: Return Statement")
def calculate_area(length, breadth):
    return 0.5*length*breadth
area = calculate_area(4, 5)
print("Area of rectangle is: ", area)


print("\nTask 7: Default Arguments")
def calculate_bill(amount, discount=10):
    print("Final amount: ", amount-discount)
calculate_bill(100)
calculate_bill(200, 20)


print("\nTask 8: Function with Multiple Arguments")
def find_average(m1, m2, m3):
    average = m1+m2+m3
    average = average/3
    return average;
average = find_average(10,20,30)
print("Average is: ", average)