class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        board_width = len(board)
        square_width = int(math.sqrt(board_width))
        row_check = [set() for _ in board]
        col_check = [set() for _ in board]
        square_check = [[set() for _ in range(square_width)] for _ in range(square_width)]

        for i in range(board_width):
            for j in range(board_width):
                curr_space = board[i][j]
                if curr_space == ".":
                    continue
                
                if curr_space in row_check[i] or curr_space in col_check[j] or curr_space in square_check[i//3][j//3]:
                    return False

                row_check[i].add(curr_space)
                col_check[j].add(curr_space)
                square_check[i//3][j//3].add(curr_space)

        return True


                    