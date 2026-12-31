row1=['😃','😃','😃']
row2=['😃','😃','😃']
row3=['😃','😃','😃']
matrix=[row1,row2,row3]
print(f"{row1}\n{row2}\n{row3}")
position=input("Enter the position to hide the money (row,coln): ")
#32
row_number=int(position[0])-1
col_number=int(position[1])-1
matrix[row_number][col_number]='💰'
print(f"{row1}\n{row2}\n{row3}")