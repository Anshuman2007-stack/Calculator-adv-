print("--------------------WELCOME TO ANSHUMAN'S CALCULATOR--------------------")
print("The operations which you can perform using this calculator is: \n 1.Addition \n 2.Subtraction \n 3.Multiplication \n 4.Division \n 5.Power(x^y) \n 6.Squareroot \n 7.Natural logarithm \n 8.Logarithm(base 10)")
o=int(input("Enter the operation no. you want to perform using the calculator:"))
if o==6:#We need only one input for taking square root and it should be positive.
    x=float(input("Enter the number for which you want square root:"))
    if x>=0:
        print("Sqrt of",x,"is",x**0.5)
    else:
        print("There is a mathematical error in the operation which you requested")
elif o==1 or o==2 or o==3 or o==4 or o==5:#We need two inputs for rest of the operations.
    x=float(input("Enter first no(x):"))
    y=float(input("Enter second no(y):"))

    if o==1:
     print(x,'+',y,'=',x+y)
     print("Thank you for using the calculator")
    elif o==2:
     print(x,'-',y,'=',x-y)
     print("Thank you for using the calculator")
    elif o==3:
     print(x,'x',y,'=',x*y)
     print("Thank you for using the calculator")
    elif o==4:
     print(x,'÷',y,'=',x/y)
     print("Thank you for using the calculator")
    elif o==5:
        if x>=0:
            print(x,'^',y,'=',x**y)
            print("Thank you for using the calculator")
        else:
            print("There is a mathematical error in the operation which you requested")            
elif o==7:# We can use taylor's series for e^x expansion. But we have to use approximation.Here, I have used only 2 terms so it has large inaccuracy.
    x=float(input("Enter the number for which you want natural logarithm(ln):"))
    if x>0:
          y=-1+(x)**0.5
          print(y)
    else:
        print("There is a mathematical error in the operation which you requested")
elif o==8:# We can use taylor's series for a^x expansion. But we have to use approximation.Here, I have used only 2 terms so it has large inaccuracy.
     x=float(input("Enter the number for which you want logarithm(base 10)(log):"))
     if x>0:
          y=-1+(1+0.8685889638*(x-1))**0.5
          print(y)
     else:
        print("There is a mathematical error in the operation which you requested")

else:
    print("You have entered a wrong command.")
#Due to time constraint I could not complete trigonometric functions but will complete using taylor's series(using approximation.    

