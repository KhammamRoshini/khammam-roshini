#!/usr/bin/env python
# coding: utf-8

# In[15]:


l1=[10,20,15,45,89,90,11,34]
l2=[] 
l2.append(l1[0])
l2.append(l1[1])
l2.append(l1[5])
l2.append(l1[7])
print(l2)


# In[54]:


l1=[10,11,23,45,78,90,42,41]
l2=[]
for ind,val in enumerate(l1):
    if val >= 40:
        l2.append(val)
print(l2)


# In[55]:


l1=[5,6,7,8,9]
l2=[]
l3=l2+l1
print(l3)


# In[63]:


l1=[10,11,13,14]
l2=[]
for l1  in l1:
    l2.append(l1+10)
print(l2)


# In[ ]:




