heights=input("Enter the heights of the students separated by spaces: ")
heights_list=heights.split()
count=0
sum=0
for height in heights_list:
    count+=1
for i in range(count):
    heights_list[i]=int(heights_list[i])    
for number in heights_list:
    sum+=number
average=sum/count
print("The average height is:", round(average))    

