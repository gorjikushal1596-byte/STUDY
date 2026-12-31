name=input("Enter your name: ")
partner_name=input("Enter your partner's name: ")
combined_names=name+partner_name
lower_combined_names=combined_names.lower()
t=lower_combined_names.count("t")   
r=lower_combined_names.count("r")
u=lower_combined_names.count("u")   
e=lower_combined_names.count("e")
true_score=t+r+u+e

l=lower_combined_names.count("l")
o=lower_combined_names.count("o")
v=lower_combined_names.count("v")
e=lower_combined_names.count("e")
love_score=l+o+v+e

final_score=int(str(true_score)+str(love_score))
if (final_score<10) or (final_score>90):
    print(f"Your score is {final_score}, you go together like coke and mentos.")  
elif (final_score>=40) and (final_score<=50):
    print(f"Your score is {final_score}, you are alright together.")
else:
    print(f"Your score is {final_score}.")