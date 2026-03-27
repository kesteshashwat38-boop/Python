print("DY Patil Agriculture & Technical University")
print("School of Engg & Technology")
name=input("Enter Your Name=")
rollno=int(input("Enter Your Roll No="))
branch=input("Enter Your Branch=")
prn=int(input("Enter Your PRN Number="))
S1=int(input("Enter the Mark Your Sub="))
S2=int(input("Enter the Mark Your Sub="))
S3=int(input("Enter the Mark Your Sub="))
S4=int(input("Enter the Mark Your Sub="))
S5=int(input("Enter the Mark Your Sub="))
Total=S1+S2+S3+S4+S5
Per=Total/5
#print("Name=",name)
#print("Roll No=",rollno)
#print("Branch=",branch)
#print("PRN Number=",prn)
print("Total Marks=",Total)
print("Percentage=",Per)
if (S1>=35 and S2>=35 and S3>=35 and S4>=35 and S5>=35):
    if Per>=90 and Per<=100:
        print("Destinction")
    elif Per>=60 and Per<=90:
        print("First Class")
    elif Per>=35 and Per<=60:
        print("Pass Class")
else:
    print("Fail")

    

    

