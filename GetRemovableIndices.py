#!/bin/python3

import math
import os
import random
import re
import sys



#
# Complete the 'getRemovableIndices' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts following parameters:
#  1. STRING str1
#  2. STRING str2
#

def getRemovableIndices(str1, str2):
    # Write your code here
    # STR1 is always one character longer than STR2
    # We hope that removing a character from STR1 will make STR1 and STR2 equal
    # If so, then we need to check left and right of that character to see if there are other indices we can remove
    # from STR1 to make STR1 and STR2 equal such as having 2 g's in STR2 and 3 G's in STR1, well we can remove any of those 3 G's
    # from STR1 as long as they are touching (to the left or right of eachother by only 1 index)
    
    # First though we need to see if they truly only differ by one character, if they differ by more, then return -1
    if len(str1) != len(str2) + 1:
        return [-1]
    
    removable = []
    found_mismatch = False
    for i in range(len(str2)):
        if str2[i] != str1[i]: # if characters don't match
            found_mismatch = True
            target_char = str1[i]
            removable.append(i)
            
            left = i - 1
            while left >= 0 and str1[left] == target_char:
                removable.append(left)
                left -= 1
                
            right = i + 1
            while right < len(str1) and str1[right] == target_char:
                removable.append(right)
                right+= 1
                
            break
                
                
    if not found_mismatch:
        target_char = str1[len(str1) - 1]
        idx = len(str1) - 1
        while idx >= 0 and str1[idx] == target_char:
            removable.append(idx)
            idx -= 1

    valid_indices = []
    for remove in removable:
        new_str1 = str1[:remove] + str1[remove+1:]
        if new_str1 == str2:
            valid_indices.append(remove)
            
    if not valid_indices:
        return [-1]
            
            
    return sorted(valid_indices)
        
if __name__ == '__main__':
    str1 = input()

    str2 = input()

    result = getRemovableIndices(str1, str2)

    print('\n'.join(map(str, result)))
