#!/usr/bin/env python
# coding: utf-8

# # Module 3: Data Structures Assignments
# ## Lesson 3.3: Sets
# ### Assignment 1: Creating and Accessing Sets
# 
# Create a set with the first 10 positive integers. Print the set.
# 
# ### Assignment 2: Adding and Removing Elements
# 
# Add the number 11 to the set created in Assignment 1. Then remove the number 1 from the set. Print the modified set.
# 
# ### Assignment 3: Set Operations
# 
# Create two sets: one with the first 5 positive integers and another with the first 5 even integers. Perform and print the results of union, intersection, difference, and symmetric difference operations on these sets.
# 
# ### Assignment 4: Set Comprehensions
# 
# Create a new set containing the squares of the first 10 positive integers using a set comprehension. Print the new set.
# 
# ### Assignment 5: Filtering Sets
# 
# Create a new set containing only the even numbers from the set created in Assignment 1 using a set comprehension. Print the new set.
# 
# ### Assignment 6: Set Methods
# 
# Create a set with duplicate elements and remove the duplicates using set methods. Print the modified set.
# 
# ### Assignment 7: Subsets and Supersets
# 
# Create two sets: one with the first 5 positive integers and another with the first 3 positive integers. Check if the second set is a subset of the first set and if the first set is a superset of the second set. Print the results.
# 
# ### Assignment 8: Frozenset
# 
# Create a frozenset with the first 5 positive integers. Print the frozenset.
# 
# ### Assignment 9: Set and List Conversion
# 
# Create a set with the first 5 positive integers. Convert it to a list, append the number 6, and convert it back to a set. Print the resulting set.
# 
# ### Assignment 10: Set and Dictionary
# 
# Create a dictionary with set keys and integer values. Print the dictionary.
# 
# ### Assignment 11: Iterating Over Sets
# 
# Create a set and iterate over the elements, printing each element.
# 
# ### Assignment 12: Removing Elements from Sets
# 
# Create a set and remove elements from it until it is empty. Print the set after each removal.
# 
# ### Assignment 13: Set Symmetric Difference Update
# 
# Create two sets and update the first set with the symmetric difference of the two sets. Print the modified first set.
# 
# ### Assignment 14: Set Membership Testing
# 
# Create a set and test if certain elements are present in the set. Print the results.
# 
# ### Assignment 15: Set of Tuples
# 
# Create a set containing tuples, where each tuple contains two elements. Print the set.

# In[1]:


s={1,2,3,4,5,6,7,8,9,10}
print(s,type(s))


# In[4]:


s={1,2,3,4,5,6,7,8,9,10}
s.add(11)
s.remove(1)
print(s,type(s))


# In[8]:


s1={1,2,3,4,5}
s2={2,4,6,8,10}
all=s1.union(s2)
print(all,type(all))
only=s1.intersection(s2)
print(only,type(only))
onlys1=s1.difference(s2)
print(onlys1,type(onlys1))
s3=s1.symmetric_difference(s2)
print(s3,type(s3))


# In[16]:


x={1,2,3,4,5,6,7,8,9,10}
squares={x**2 for x in range(1,11)}
print(squares)


# In[12]:


s={1,2,3,4,5,6,7,8,9,10}
even_numbers = { num for num in s if num%2==0}
print(even_numbers)


# In[19]:


s={10,20,30,50,40,10,20,40}
s.remove(10)
s.remove(20)
s.remove(40)
print(s,type(s))


# In[23]:


s1={1,2,3,4,5}
s2={1,2,3}
s2.issubset(s1)
print(s2.issubset(s1))
s1.issuperset(s2)
print(s1.issuperset(s2))


# In[24]:


numbers = frozenset({1, 2, 3, 4, 5})
print(numbers)


# In[27]:


s1={1,2,3,4,5}
s2=list(s1)
print(s2,type(s2))
s2.append(6)
print(s1,type(s1))


# In[28]:


dict={"a":1,"b":2,"c":3,"d":4}
print(dict)


# In[33]:


s={1,"van","guido",2+3j}
print(s,type(s))
s.pop()
print(s,type(s))
s.pop()
print(s,type(s))
s.pop()
print(s,type(s))
s.pop()
print(s,type(s))


# In[37]:


s={"hyd","rossum",34.44,3,3+4j}
print(s,type(s))
s.remove("hyd")
print(s,type(s))
s.remove("rossum")
print(s,type(s))
s.remove(34.44)
print(s,type(s))
s.remove(3)
print(s,type(s))
s.remove(3+4j)
print(s,type(s))

print(s,type(s))
s.remove(100)      


# In[45]:


s1={1,2,3,4,5}
s2={4,5,6,7,8,9,10}
s1.add(12)
s1=s1.symmetric_difference(s2)
print(s1,type(s1))


# In[1]:


s1={1,2,3,4,5}
print(1 in s1)
print(10 in s1)
print(4 in s1)


# In[4]:


s1={(1,'a'),(2,'b'),(3,'c')}
print(s1)


# In[ ]:




