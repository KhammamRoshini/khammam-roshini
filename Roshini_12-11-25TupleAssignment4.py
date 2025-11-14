#!/usr/bin/env python
# coding: utf-8

# # Module 3: Data Structures Assignments
# ## Lesson 3.2: Tuples
# ### Assignment 1: Creating and Accessing Tuples
# 
# Create a tuple with the first 10 positive integers. Print the tuple.
# 
# ### Assignment 2: Accessing Tuple Elements
# 
# Print the first, middle, and last elements of the tuple created in Assignment 1.
# 
# ### Assignment 3: Tuple Slicing
# 
# Print the first three elements, the last three elements, and the elements from index 2 to 5 of the tuple created in Assignment 1.
# 
# ### Assignment 4: Nested Tuples
# 
# Create a nested tuple representing a 3x3 matrix and print the matrix. Access and print the element at the second row and third column.
# 
# ### Assignment 5: Tuple Concatenation
# 
# Concatenate two tuples: (1, 2, 3) and (4, 5, 6). Print the resulting tuple.
# 
# ### Assignment 6: Tuple Methods
# 
# Create a tuple with duplicate elements and count the occurrences of an element. Find the index of the first occurrence of an element in the tuple.
# 
# ### Assignment 7: Unpacking Tuples
# 
# Create a tuple with 5 elements and unpack it into 5 variables. Print the variables.
# 
# ### Assignment 8: Tuple Conversion
# 
# Convert a list of the first 5 positive integers to a tuple. Print the tuple.
# 
# ### Assignment 9: Tuple of Tuples
# 
# Create a tuple containing 3 tuples, each with 3 elements. Print the tuple of tuples.
# 
# ### Assignment 10: Tuple and List
# 
# Create a tuple with the first 5 positive integers. Convert it to a list, append the number 6, and convert it back to a tuple. Print the resulting tuple.
# 
# ### Assignment 11: Tuple and String
# 
# Create a tuple with the characters of a string. Join the tuple elements into a single string. Print the string.
# 
# ### Assignment 12: Tuple and Dictionary
# 
# Create a dictionary with tuple keys and integer values. Print the dictionary.
# 
# ### Assignment 13: Nested Tuple Iteration
# 
# Create a nested tuple and iterate over the elements, printing each element.
# 
# ### Assignment 14: Tuple and Set
# 
# Create a tuple with duplicate elements. Convert it to a set to remove duplicates and print the resulting set.
# 
# ### Assignment 15: Tuple Functions
# 
# Write functions that take a tuple and return the minimum, maximum, and sum of the elements. Print the results for a sample tuple.

# In[1]:


t1=1,2,3,4,5,6,7,8,9,10
print(t1,type(t1))


# In[20]:


t1=1,2,3,4,5,6,7,8,9,10
print(t1[0],t1[5],t1[-1])


# In[32]:


t1=1,2,3,4,5,6,7,8,9,10
print(t1[0:3],t1[7:11],t1[3:6])


# In[23]:


m1=(1,2,3),(4,5,6),(7,8,9)
for val in m1:
    print(val)
m1[1][2]


# In[24]:


t1=(1,2,3)
t2=(4,5,6)
t3=t1+t2
print(t3)


# In[31]:


t1=1,2,3,4,5,6,7,8,9
print(t1.count(1),t2.count(4))
print(t1.index(1),t1.index(4))


# In[43]:


t1=1,2,3,4,5,
print(t1,type(t1))
a,b,c,d,e=t1
print(a,b,c,d,e)


# In[54]:


l1=[1,2,3,4,5]
print(l1,type(l1))
t1=tuple(l1)
print(t1,type(t1))


# In[53]:


t1=(1,2,3),(4,5,6),(7,8,9)
print(t1,type(t1))
print(t1[0],t1[1],t1[2])


# In[64]:


t1=(1,2,3,4,5)
print(t1,type(t1))
l1=list(t1)
print(l1,type(l1))
l1.append(6)
t2=tuple(l1)
print(t2,type(t2))


# In[67]:


s="p","Y","T","H","O","N"
print(s,type(s))


# In[80]:


d={1:"a",2:"b",3:"c",4:"d"}
print(d,type(d))


# In[ ]:


t1=1,2,3,4,5,6,7,8,9
print(t1,type(t1))


# In[ ]:




