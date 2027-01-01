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