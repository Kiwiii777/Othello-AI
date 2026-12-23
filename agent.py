import random

WEIGHT_MATRIX = [
    [100, -20, 10, 5, 5, 10, -20, 100],
    [-20, -50, -2, -2, -2, -2, -50, -20],
    [10, -2, 1, 1, 1, 1, -2, 10],
    [5, -2, 1, 0, 0, 1, -2, 5],
    [5, -2, 1, 0, 0, 1, -2, 5],
    [10, -2, 1, 1, 1, 1, -2, 10],
    [-20, -50, -2, -2, -2, -2, -50, -20],
    [100, -20, 10, 5, 5, 10, -20, 100],
]


class HumanPlayer:
    def __init__(self, player):
        self.player = player
        self.is_human = True

    def get_move(self, state):
        return None


class RandomAgent:
    def __init__(self, player):
        self.player = player
        self.is_human = False

    def get_move(self, state):
        valid_moves = state.get_valid_moves(self.player)
        if not valid_moves:
            return None
        return random.choice(valid_moves)


class MinimaxAgent:
    def __init__(self, player, depth=3):
        self.player = player
        self.opponent = 'W' if player == 'B' else 'B'
        self.depth = depth
        self.is_human = False
        self.nodes_evaluated = 0

    def get_move(self, state):
        self.nodes_evaluated = 0
        _, best_move = self.minimax(state, self.depth, float('-inf'), float('inf'), True)
        return best_move

    def evaluate(self, state):
        black_count, white_count = state.get_counts()
        my_pieces = black_count if self.player == 'B' else white_count
        opp_pieces = white_count if self.player == 'B' else black_count

        if state.is_terminal():
            if my_pieces > opp_pieces:
                return 10000
            elif my_pieces < opp_pieces:
                return -10000
            else:
                return 0

        score = 0
        for r in range(8):
            for c in range(8):
                if state.grid[r][c] == self.player:
                    score += WEIGHT_MATRIX[r][c]
                elif state.grid[r][c] == self.opponent:
                    score -= WEIGHT_MATRIX[r][c]
        return score

    def minimax(self, state, depth, alpha, beta, maximizing_player):
        if depth == 0 or state.is_terminal():
            self.nodes_evaluated += 1
            return self.evaluate(state), None

        current_player = self.player if maximizing_player else self.opponent
        valid_moves = state.get_valid_moves(current_player)

        # Edge Case: Current player has no moves, but game is NOT over
        if not valid_moves:
            # Pass the turn to the opponent at depth - 1
            score, _ = self.minimax(state, depth - 1, alpha, beta, not maximizing_player)
            return score, None

        best_move = None
        if maximizing_player:
            best_score = float('-inf')
            for move in valid_moves:
                sim_state = state.clone()
                sim_state.make_move(move[0], move[1], current_player)
                # Note: Check who sim_state.current_player is, or pass `not maximizing_player`
                next_maximizing = (sim_state.current_player == self.player)
                score, _ = self.minimax(sim_state, depth - 1, alpha, beta, next_maximizing)
                if score > best_score:
                    best_score = score
                    best_move = move
                # --- NEW ALPHA-BETA LINES
                alpha = max(alpha, score)
                if beta <= alpha:
                    break # Beta cut-off (Prune!)
            return best_score, best_move
        else: # Minimizing player
            best_score = float('inf')
            for move in valid_moves:
                sim_state = state.clone()
                sim_state.make_move(move[0], move[1], current_player)
                next_maximizing = (sim_state.current_player == self.player)
                score, _ = self.minimax(sim_state, depth - 1, alpha, beta, next_maximizing)
                if score < best_score:
                    best_score = score
                    best_move = move
                # --- NEW ALPHA-BETA LINES
                beta = min(beta, score)
                if beta <= alpha:
                    break # Alpha cut-off (Prune!)
            return best_score, best_move