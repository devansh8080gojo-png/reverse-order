#Input a number greater then 1
n = int(input("please input a number lager then 1:"))

#print the numbers from n to 1
print("the numebrs from {0} to {1} are".format(n,1))

#loop to print numbers
for i in range(n,0,-1):
    print(i)