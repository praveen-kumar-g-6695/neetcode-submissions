class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        seen_row = [set() for _ in range(9)]
        seen_col = [set() for _ in range(9)]
        seen_box = [set() for _ in range(9)]


        for row_idx in range(9):
            for col_idx in range(9):
                curr = board[row_idx][col_idx]
                if curr == ".":
                    continue
                
                box_idx = (row_idx // 3) * 3 + (col_idx // 3)

                if curr in seen_row[row_idx] or curr in seen_col[col_idx] or curr in seen_box[box_idx]:
                    return False
                
                seen_row[row_idx].add(curr)
                seen_col[col_idx].add(curr)
                seen_box[box_idx].add(curr)
                
        return True