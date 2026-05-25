print("Welcome to my quiz")
score = 0
answer1 = input("Which team won the 2025 IPL season?\n1. RCB\n2.PBKS\n3.RR\n4.SRH")
if answer1 == ("RCB")or answer1 == ("rcb"):
    print("Your answer is correct ")
    score+=10
else :
    print("It is wrong")

answer2 = input("Which of them is an union territory \n1.Jammu and Kashmir\n2.ANdaman and Nicobar islands\n3.Option 1 and 2 both\n4.Chennai")
if answer1 == ("Option 1 and 2"):
    print("Your answer is correct ")
    score+=10
else :
    print("It is wrong")
print("Your final score is",score)