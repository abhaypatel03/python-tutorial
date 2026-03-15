marks = int(input("enter your marks: "))
age = int(input("enter your age: "))

if marks >= 80:
    print("Good marks")

    if age >= 18:
        print("You are adult student")
    else:
        print("You are school student")

elif marks >= 50:
    print("Average marks")

    if age >= 18:
        print("Adult student")
    else:
        print("Young student")

else:
    print("Low marks")

    if age >= 18:
        print("Need improvement")
    else:
        print("Study more")