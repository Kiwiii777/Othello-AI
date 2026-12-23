DIRECTIONS = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1)
]


class OthelloModel:
    def __init__(self):
        self.grid = [['.' for _ in range(8)] for _ in range(8)]
        self.grid[3][3] = 'W'
        self.grid[4][4] = 'W'
        self.grid[3][4] = 'B'
        self.grid[4][3] = 'B'
        self.current_player = 'B'
        self.turn_skipped = False

    def clone(self):
        new_model = OthelloModel()
        new_model.grid = [row[:] for row in self.grid]
        new_model.current_player = self.current_player
        new_model.turn_skipped = self.turn_skipped
        return new_model

    def _in_bounds(self, r, c):
        return 0 <= r < 8 and 0 <= c < 8

    def _get_flips_in_direction(self, r, c, dr, dc, player):
        flips = []
        curr_r, curr_c = r + dr, c + dc
        opponent = 'W' if player == 'B' else 'B' # Adjust to match your representation
        while self._in_bounds(curr_r, curr_c):
            cell = self.grid[curr_r][curr_c]
            if cell == opponent:
                flips.append((curr_r, curr_c))
                curr_r += dr
                curr_c += dc
            elif cell == player:
                # Hit our own piece! Return everything bracketed in between
                return flips
            else:
                # Hit an empty square before bracketing; invalid ray
                return []
        return [] # Hit the edge of the board without bracketing

    def get_flips(self, r, c, player):
        if not self._in_bounds(r, c) or self.grid[r][c] != '.':
            return []
        all_flips = []
        for dr, dc in DIRECTIONS:
            all_flips.extend(self._get_flips_in_direction(r, c, dr, dc, player))
        return all_flips

    def get_valid_moves(self, player):
        valid_moves = []
        for r in range(8):
            for c in range(8):
                if len(self.get_flips(r, c, player)) > 0:
                    valid_moves.append((r, c))
        return valid_moves

    def make_move(self, r, c, player):
        flips = self.get_flips(r, c, player)
        if not flips:
            return False

        self.grid[r][c] = player
        for fr, fc in flips:
            self.grid[fr][fc] = player

        opponent = 'W' if player == 'B' else 'B'
        if self.get_valid_moves(opponent):
            self.current_player = opponent
            self.turn_skipped = False
        elif self.get_valid_moves(player):
            self.current_player = player
            self.turn_skipped = True
        else:
            self.current_player = opponent
            self.turn_skipped = False

        return True

    def is_terminal(self):
        return len(self.get_valid_moves('B')) == 0 and len(self.get_valid_moves('W')) == 0

    def get_counts(self):
        black_count = 0
        white_count = 0
        for row in self.grid:
            for cell in row:
                if cell == 'B':
                    black_count += 1
                elif cell == 'W':
                    white_count += 1
        return black_count, white_count