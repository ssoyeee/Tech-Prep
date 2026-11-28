class Solution(object):
    def exist(self, board, word):
        """
        :type board: List[List[str]]
        :type word: str
        :rtype: bool
        """
        m = len(board)
        n = len(board[0])
    
        first = sum(row.count(word[0]) for row in board)
        last = sum(row.count(word[-1]) for row in board)
        
        if first==0 or last == 0:
            return False
        

        result = False
        visited_set = set()    

        def dfs(i, j, visited_set, word, index):
            if index == len(word):
                return True
            if i < 0 or j < 0 or i > m-1  or j > n-1 or (i,j) in visited_set or word[index] != board[i][j]:
                return False
            visited_set.add((i,j))

            # dfs for every direciton - 4
            result = (dfs(i+1, j, visited_set, word, index+1) or
            dfs(i, j+1, visited_set, word, index+1) or
            dfs(i-1, j, visited_set, word, index+1) or
            dfs(i, j-1, visited_set, word, index+1))

            visited_set.remove((i,j))
            return result
        
        for i in range(m):
            for j in range(n):
                if board[i][j] == word[0]:
                    if dfs(i, j, visited_set, word, 0):
                        return True
        return False