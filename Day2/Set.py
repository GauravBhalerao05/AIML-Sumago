print("Task 2: Set – Remove Duplicate Numbers")
list = [10, 20, 10, 30, 20, 40, 30]
my_set = set(list)
print("Unique elements in set: ", my_set)
my_set.add(60)
my_set.pop()
print("Set after adding and removing elements: ", my_set)


# Task 3: Dictionary – Student Information
print("\nTask 3: Dictionary – Student Information")
dic = {
    "name" : "Gaurav",
    "age" : 20,
    "course" : "AIML",
    "city" : "nashik"
}
print(dic)
dic["city"] = "Sinnar"
dic["college"] = "KKWIEER"
print("Final output: ", dic)