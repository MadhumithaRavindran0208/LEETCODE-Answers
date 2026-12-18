class Solution(object):
    def mapWordWeights(self, words, weights):
        alpha="zyxwvutsrqponmlkjihgfedcba"
        r=[]
        for w in words:
            total=0
            for a in w:
                total+=weights[ord(a)-97]
            r.append(alpha[total%26])
        return "".join(r)