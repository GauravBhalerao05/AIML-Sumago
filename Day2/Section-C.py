print("\nTask 9: Student Result Manager")
name = input("Student's name: ")
my_tuple = tuple(map(int, input("Enter 3 subject marks: ").split()))
dic = {
    name : my_tuple
}
def Total():
    return sum(my_tuple)
def average():
    return sum(my_tuple) / len(my_tuple)
print("Student Details: name-> ", name, " Total-> ", Total(), " Average-> ", average())

print("\nTask 10: Unique Course Registration")
python_students = {"gaurav","tejas","nachiket"}
java_students = {"rushikesh","tejas","raj"}
print("students enrolled in both courses: ", python_students & java_students)
print("students enrolled only in Python: ", python_students - java_students)
print("all unique students across both courses: ", python_students - java_students, java_students - python_students)


print("\nTask 11: Mini Shopping Bill")
dic = {
    "parle" : 10,
    "happy" : 5,
    "oreo" : 20,
    "monaco" : 15
}

def generate_bill(total,discount=5):
    return total - (discount*total)/100

selected = input("Enter the product names: ").split()
sum = 0
for i in selected:
    sum += dic[i]
print("Bill: ", generate_bill(sum))
dis = int(input("Enter desired discount: "))
print("Bill after user defined discount:" ,generate_bill(sum, dis))