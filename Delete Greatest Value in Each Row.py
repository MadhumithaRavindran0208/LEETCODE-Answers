class Solution(object):
    def deleteGreatestValue(self, grid):
        l=0
        for i in grid:
            i.sort()
        for i in zip(*grid):
            l+=max(i)
        return l