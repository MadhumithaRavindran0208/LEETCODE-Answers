class Solution(object):
    def diagonalSort(self, mat):
        m=len(mat)
        n=len(mat[0])
        diags = defaultdict(list)
        for i in range(m):
            for j in range(n):
                diags[i-j].append(mat[i][j])
        for i in diags:
            diags[i].sort(reverse=True)
        for i in range(m):
            for j in range(n):
                mat[i][j]=diags[i-j].pop()
        return mat