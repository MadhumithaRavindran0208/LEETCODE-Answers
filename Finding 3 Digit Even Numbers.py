from itertools import permutations
class Solution(object):
    def findEvenNumbers(self, digits):
        a=[]
        digits.sort()
        for i in permutations(digits,3):
            if i[0]!=0:
                b=i[0]*100+i[1]*10+i[2]
                if b%2==0:a.append(b)    
        return sorted(list(set(a)))
from collections import Counter
class Solution(object):
    def findEvenNumbers(self, digits):
        a=[]
        freq=Counter(digits)  
        for num in range(100,1000,2):
            d=Counter([num//100,(num//10)%10,num%10])
            if all(d[x]<=freq[x] for x in d):
                a.append(num)
        return a
                