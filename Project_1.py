print(".......Welcome to the Interactive Pesonal Data Collector .....\n")

a=input("Please Enter your name : ")
b=int(input("Please Enter your Age : "))
c=float(input("Please Enter your height in meters : "))
d=int(input("Please Enter your favourite number : "))



print("\n......Thank you! Here Is the information we collected ...... \n")

print("Name : ",a," / Type",type(a))
print("Memory Address : ",id(a))

print("\nAge : ",b," / Type",type(b))
print("Memory Address : ",id(b))


print("\nHeight : ",c," / Type",type(c))
print("Memory Address : ",id(c))


print("\nFavourite number : ",d," / Type",type(d))
print("Memory Address : ",id(d))


current_year=0
current_year=int(input("\nEnter the current year : "))
current_year=current_year-b
print("Yor Birth year is : ",current_year)


print("\nThank you for using the personal  Data Collector . Goodbye!")
