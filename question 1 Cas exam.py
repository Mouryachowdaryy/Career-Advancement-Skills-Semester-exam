#!/usr/bin/env python
# coding: utf-8

# In[1]:


def remove_duplicates(numbers):
    unique_list=[]
    for num in numbers:
        if num not in unique_list:
            unique_list.append(num)
    return unique_list
numbers = [4,2,4,5,2,3,5,1]
print(remove_duplicates(numbers))


# In[ ]:




