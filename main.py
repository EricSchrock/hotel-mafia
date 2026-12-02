import os
import random

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def setup() -> tuple[int, int]:
    try:
        height = int(input("Board height: "))
        width = int(input("Board width: "))
    except ValueError:
        print("Invalid input. Please enter positive integers for height and width.")
        return setup()

    if height <= 0 or width <= 0:
        print("Both height and width must be positive integers. Please try again.")
        return setup()

    return height, width

def choose_tile(hand: list[tuple[int, int]]) -> tuple[int, int]:
    print("Your hand:")
    for i, (row, col) in enumerate(hand):
        print(f"{i + 1}: {get_tile_name((row, col))}")

    while True:
        try:
            choice = int(input(f"Choose a tile to place (1-{len(hand)}): "))
            if 1 <= choice <= len(hand):
                return hand[choice - 1]
            else:
                print(f"Invalid choice. Please enter a number between 1 and {len(hand)}.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def get_tile_name(tile: tuple[int, int]) -> str:
    row, col = tile
    row = chr(ord("A") + row % 26) * (row // 26 + 1)
    return f"{row}-{col+1}"

class Board:
    def __init__(self, height: int, width: int):
        self.height = height
        self.width = width
        self.board = [[False for _ in range(width)] for _ in range(height)]

    def is_full(self) -> bool:
        return all(all(row) for row in self.board)

    def get_hand(self, size: int=5) -> list[tuple[int, int]]:
        empty_cells = [
            (row, col)
            for row, cells in enumerate(self.board)
            for col, value in enumerate(cells)
            if value is False
        ]

        return random.sample(empty_cells, min(size, len(empty_cells)))

    def place_tile(self, tile: tuple[int, int]):
        if not self._is_tile_valid(tile) or not self._is_tile_empty(tile):
            raise ValueError("Tile is out of bounds or already occupied.")

        row, col = tile
        self.board[row][col] = True

    def _is_tile_valid(self, tile: tuple[int, int]) -> bool:
        row, col = tile
        return 0 <= row < self.height and 0 <= col < self.width

    def _is_tile_empty(self, tile: tuple[int, int]) -> bool:
        row, col = tile
        return not self.board[row][col]

    def render(self):
        cell_width = len(get_tile_name((self.height, self.width)))

        for row in range(self.height):
            print(f"+{"-"*cell_width}" * self.width + "+")
            for col in range(self.width):
                if self._is_tile_empty((row, col)):
                    print(f"|\033[90m{get_tile_name((row, col)):^{cell_width}}\033[0m", end="")
                else:
                    print("|" + "█"*cell_width, end="")
            print("|")
        print(f"+{"-"*cell_width}" * self.width + "+")

def main():
    clear_screen()
    height, width = setup()
    board = Board(height, width)

    while not board.is_full():
        clear_screen()
        board.render()
        hand = board.get_hand()
        tile = choose_tile(hand)
        board.place_tile(tile)

    clear_screen()
    board.render()
    print("Game over!")

if __name__ == "__main__":
    main()
