# Using variables in Python
name ="Sonali"
print("My name is", name)

a,b,c= 1,2,3                #assigning multiple values to multiple variables at a time
print(a,b,c)

x,y,z= 1, 3.4, "Python"     #values as different data types
print(x,y,z)

p=q=r=20                    #assigning same value to multiple variables
print(p,q,r)

x = 1
y = x                        #variable reassignment
y = y + 1
print(x, y)

a, b = "Sentinel", "LISS 4"
a, b = b, a                        #variable swapping
print(a, b)

word = "Python"
length = len(word)                        #counting the length of a string using len() function
print("Length of the word:", length)