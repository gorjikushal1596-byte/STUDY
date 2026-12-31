numbers=input("Enter the numbers into list:")
numbers_list=numbers.split()
for i in range(len(numbers_list)):
    numbers_list[i]=int(numbers_list[i])
max_number=numbers_list[0]
for number in numbers_list:
    if number>max_number:
        max_number=number
print("The maximum number in the list is:", max_number)    
