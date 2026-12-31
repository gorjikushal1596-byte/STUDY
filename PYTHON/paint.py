import math
def paint_calculation(height,width,cover):
    area=height*width
    no_of_cans=math.ceil(area/cover)
    print(f"You need {no_of_cans} cans of paint.")

h=int(input("Enter the height of the wall: "))
w=int(input("Enter the width of the wall: "))
c=int(input("Enter the coverage of the paint: "))
paint_calculation(height=h,width=w,cover=c)
