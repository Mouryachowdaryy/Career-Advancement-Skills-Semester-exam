#!/usr/bin/env python
# coding: utf-8

# In[2]:


def find_pairs(numbers,target):
    pairs=[]
    used = []
    for i in range(len(numbers)):
        for j in range(i+1,len(numbers)):
            if numbers[i]+numbers[j]==target:
                pair = (numbers[i],numbers[j])
                if pair not in used and pair[::-1] not in used:
                    pairs.append(pair)
                    used.append(pair)
    return pairs
numbers = [2, 4, 3, 5, 7, 8, -1]
target = 6
print(find_pairs(numbers,target))


# In[ ]:




