n=input("Enter a number --")
for i in range(0,101):
    if(n%2 & n%4==0):
        print("Fizz")
    elsif(n%3 & n%6==0):
        print("Buzz") 
    elif(n%5==0):
        print("Fizzbuzz")
    elif(n%7==0):
        print("Seven")  
    else:
        print("Invalid statement")       