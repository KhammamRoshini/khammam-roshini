#!/usr/bin/env python
# coding: utf-8

# In[1]:


print("Hello,World!")


# In[4]:


i=input("Enter a name: ")
b="My name is:"
print(b,i)


# In[6]:


a=int(input("Enter a number: "))
if(a>0):
    print("number is positive: ")
if(a<0):
    print("number is negative: ")
if(a==0):
    print("number is zero: ")


# In[14]:


a=int(input("enter the first number: "))
b=int(input("enter the second number: "))
c=int(input("enter the third number: "))
if(a>b and a>c):
    print("the largest number is:",a)
elif(b>a and b>c):
    print("the largest number is:",b)
else:
    print("the largest number is:",c)




# In[16]:


n=int(input("Enter the number:"))
fact=1
for i in range(1,n+1):
    print(fact)


# In[18]:


a,b,c,d=4,4.5,"hlo",True
print(a,type(a))
print(b,type(b))
print(c,type(c))
print(d,type(d))


# In[19]:


a,b=5,15
a,b=b,a
print(a,b)


# In[20]:


a=float(input("Enter the value to convert from celsius to Fahrenheit:"))
F=(a*1.8)+32
print(F)


# In[3]:


a=input("Enter the first string:")
b=input("Enter the second string:")
c=a+b
print(c)


# In[2]:


a=5
print(a,type(a))


# In[4]:


a=5
b=10
print(a+b)
print(a-b)
print(a*b)
print(a/b)


# In[6]:


a=5
b=15
print(a and b)
print(a or b)
print(not a)


# In[1]:


num=int(input("Enter a number:"))
print("square of a number is:",num*num)


# In[4]:


num=int(input("Enter a number:"))
if(num%2==0):
   print("number is even")
else:
   print("number is odd")


# In[17]:


a=int(input("Enter the numbers:"))
n=a*(a+1)/2
print("sum of the first n natural numbers is :",n)
      


# In[10]:


year=int(input("Enter the year"))
if(year%4==0 or year%100==0):
    print("year is leap year")
else:
    print("year is not leap year")


# In[12]:


a="PYTHON"
b=len(a)-1
c=""
while(b>=0):
    c=c+list(a)[b]
    b=b-1
    print(c)


# In[15]:


a="madam"
b=len(a)-1
c=""
while(b>=0):
    c=c+list(a)[b]
    b=b-1   
if(a==c):
    print("string is a palindrome")
else:
    print("string is not a palindrome")

    


# In[ ]:





# In[ ]:




