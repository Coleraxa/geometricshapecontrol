print("""
***************************************
WELCOME TO THE GEOMETRIC SHAPE CALCULATION PROGRAM
***************************************

Select your operation:
1.Quadrilateral
2.Triangle

""")
a = input("Select Operation: ")

if(a == "1"):
    side1 = int(input("Enter side 1: "))
    side2 = int(input("Enter side 2: "))
    side3 = int(input("Enter side 3: "))
    side4 = int(input("Enter side 4: "))
    if(side1 == side2 == side3 == side4):
        print("This geometric shape is a Square")
    elif(side1 == side2 and side3 == side4):
        print("This geometric shape is a Rectangle")
    elif(side1 == side3 and side2 == side4):
        print("This geometric shape is a Rectangle")
    elif(side1 == side4 and side2 == side3):
        print("This geometric shape is a Rectangle")
    else:
        print("This is an irregular Quadrilateral")
elif(a == "2"):
    side1 = int(input("Enter side 1: "))
    side2 = int(input("Enter side 2: "))
    side3 = int(input("Enter side 3: "))

    if( abs(side1 - side2) < side3 < side1 + side2 and
        abs(side1 - side3) < side2 < side1 + side3 and
        abs(side2 - side3) < side1 < side2 + side3):

        if(side1 == side2 == side3):
            print("This triangle is an Equilateral Triangle")
        elif(side1 == side2 or side1 == side3 or side2 == side3):
            print("This triangle is an Isosceles Triangle")
        else:
            print("This is a Scalene Triangle")
    else:
        print("These values do not form a triangle")
