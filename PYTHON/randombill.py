import random
names=input("Enter names separated by a comma: ")
name_list=names.split(",")
random_index=random.randint(0, len(name_list)-1)
print(f"{name_list[random_index]} will pay the bill.")