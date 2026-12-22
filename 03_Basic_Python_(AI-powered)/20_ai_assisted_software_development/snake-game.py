import random
import tkinter as tk


CELL_SIZE = 24
COLUMNS = 25
ROWS = 20
BOARD_WIDTH = CELL_SIZE * COLUMNS
BOARD_HEIGHT = CELL_SIZE * ROWS

BACKGROUND = "#101820"
PANEL = "#182630"
BOARD_COLOR = "#0C141A"
GRID_COLOR = "#17252E"
SNAKE_COLOR = "#55D68B"
SNAKE_HEAD_COLOR = "#8BFFC0"
FOOD_COLOR = "#FF647C"
TEXT_COLOR = "#F2F6F8"
MUTED_COLOR = "#9AABB5"
ACCENT_COLOR = "#55D68B"


class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Snake")
        self.root.configure(bg=BACKGROUND)
        self.root.resizable(False, False)

        self.best_score = 0
        self.after_id = None
        self.state = "ready"

        self._build_ui()
        self._reset_game()
        self._render()

        self.root.bind("<KeyPress>", self._on_key)
        self.root.bind("<space>", self._on_key)
        self.root.focus_set()

    def _build_ui(self):
        container = tk.Frame(self.root, bg=BACKGROUND, padx=24, pady=20)
        container.pack()

        title_row = tk.Frame(container, bg=BACKGROUND)
        title_row.pack(fill="x", pady=(0, 14))

        tk.Label(
            title_row,
            text="SNAKE",
            font=("Segoe UI", 25, "bold"),
            bg=BACKGROUND,
            fg=TEXT_COLOR,
        ).pack(side="left")

        tk.Label(
            title_row,
            text="CLASSIC ARCADE",
            font=("Segoe UI", 9, "bold"),
            bg=BACKGROUND,
            fg=MUTED_COLOR,
        ).pack(side="left", padx=(12, 0), pady=(9, 0))

        stats = tk.Frame(container, bg=BACKGROUND)
        stats.pack(fill="x", pady=(0, 14))

        score_card = tk.Frame(stats, bg=PANEL, padx=16, pady=9)
        score_card.pack(side="left", fill="x", expand=True, padx=(0, 6))

        best_card = tk.Frame(stats, bg=PANEL, padx=16, pady=9)
        best_card.pack(side="left", fill="x", expand=True, padx=(6, 0))

        tk.Label(
            score_card,
            text="SCORE",
            font=("Segoe UI", 8, "bold"),
            bg=PANEL,
            fg=MUTED_COLOR,
        ).pack(anchor="w")

        self.score_label = tk.Label(
            score_card,
            text="0",
            font=("Segoe UI", 17, "bold"),
            bg=PANEL,
            fg=TEXT_COLOR,
        )
        self.score_label.pack(anchor="w")

        tk.Label(
            best_card,
            text="BEST",
            font=("Segoe UI", 8, "bold"),
            bg=PANEL,
            fg=MUTED_COLOR,
        ).pack(anchor="w")

        self.best_label = tk.Label(
            best_card,
            text="0",
            font=("Segoe UI", 17, "bold"),
            bg=PANEL,
            fg=ACCENT_COLOR,
        )
        self.best_label.pack(anchor="w")

        self.canvas = tk.Canvas(
            container,
            width=BOARD_WIDTH,
            height=BOARD_HEIGHT,
            bg=BOARD_COLOR,
            highlightthickness=1,
            highlightbackground="#263943",
        )
        self.canvas.pack()

        footer = tk.Frame(container, bg=BACKGROUND)
        footer.pack(fill="x", pady=(14, 0))

        self.status_label = tk.Label(
            footer,
            text="",
            font=("Segoe UI", 9),
            bg=BACKGROUND,
            fg=MUTED_COLOR,
        )
        self.status_label.pack(side="left", pady=8)

        self.action_button = tk.Button(
            footer,
            text="Start Game",
            command=self._toggle_state,
            font=("Segoe UI", 10, "bold"),
            bg=ACCENT_COLOR,
            fg="#102018",
            activebackground="#76EAA6",
            activeforeground="#102018",
            relief="flat",
            padx=18,
            pady=8,
            cursor="hand2",
        )
        self.action_button.pack(side="right")

    def _reset_game(self):
        start_x = COLUMNS // 2
        start_y = ROWS // 2

        self.snake = [
            (start_x, start_y),
            (start_x - 1, start_y),
            (start_x - 2, start_y),
        ]
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.score = 0
        self.speed = 140
        self.food = self._new_food()

    def _new_food(self):
        empty_cells = [
            (x, y)
            for x in range(COLUMNS)
            for y in range(ROWS)
            if (x, y) not in self.snake
        ]
        return random.choice(empty_cells) if empty_cells else None

    def _toggle_state(self):
        if self.state in ("ready", "game_over", "won"):
            self._start_game()
        elif self.state == "running":
            self._pause_game()
        elif self.state == "paused":
            self._resume_game()

    def _start_game(self):
        self._cancel_timer()
        self._reset_game()
        self.state = "running"
        self._render()
        self._schedule_tick()

    def _pause_game(self):
        self.state = "paused"
        self._cancel_timer()
        self._render()

    def _resume_game(self):
        self.state = "running"
        self._render()
        self._schedule_tick()

    def _schedule_tick(self):
        if self.state == "running" and self.after_id is None:
            self.after_id = self.root.after(self.speed, self._tick)

    def _cancel_timer(self):
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    def _tick(self):
        self.after_id = None
        if self.state != "running":
            return

        self._move_snake()
        self._render()
        self._schedule_tick()

    def _move_snake(self):
        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        growing = new_head == self.food
        body_to_check = self.snake if growing else self.snake[:-1]

        hit_wall = not (
            0 <= new_head[0] < COLUMNS and 0 <= new_head[1] < ROWS
        )
        if hit_wall or new_head in body_to_check:
            self.state = "game_over"
            return

        self.snake.insert(0, new_head)

        if growing:
            self.score += 10
            self.best_score = max(self.best_score, self.score)
            self.speed = max(60, 140 - (self.score // 10) * 5)
            self.food = self._new_food()

            if self.food is None:
                self.state = "won"
        else:
            self.snake.pop()

    def _on_key(self, event):
        key = event.keysym.lower()

        if key == "space":
            self._toggle_state()
            return

        directions = {
            "up": (0, -1),
            "w": (0, -1),
            "down": (0, 1),
            "s": (0, 1),
            "left": (-1, 0),
            "a": (-1, 0),
            "right": (1, 0),
            "d": (1, 0),
        }

        requested_direction = directions.get(key)
        if requested_direction is None:
            return

        if self.state in ("ready", "game_over", "won"):
            self._start_game()

        dx, dy = requested_direction
        current_dx, current_dy = self.next_direction

        # Prevent turning directly back into the snake.
        if (dx, dy) != (-current_dx, -current_dy):
            self.next_direction = (dx, dy)

    def _render(self):
        self.canvas.delete("all")

        for x in range(0, BOARD_WIDTH, CELL_SIZE):
            self.canvas.create_line(
                x, 0, x, BOARD_HEIGHT, fill=GRID_COLOR
            )
        for y in range(0, BOARD_HEIGHT, CELL_SIZE):
            self.canvas.create_line(
                0, y, BOARD_WIDTH, y, fill=GRID_COLOR
            )

        if self.food is not None:
            self._draw_food(*self.food)

        for index, (x, y) in enumerate(self.snake):
            padding = 3
            color = SNAKE_HEAD_COLOR if index == 0 else SNAKE_COLOR
            self.canvas.create_rectangle(
                x * CELL_SIZE + padding,
                y * CELL_SIZE + padding,
                (x + 1) * CELL_SIZE - padding,
                (y + 1) * CELL_SIZE - padding,
                fill=color,
                outline="",
            )

        self._draw_eyes()

        self.score_label.config(text=str(self.score))
        self.best_label.config(text=str(self.best_score))

        if self.state == "ready":
            self.status_label.config(text="Arrow keys or WASD to move  ·  Space to pause")
            self.action_button.config(text="Start Game")
            self._draw_overlay("READY?", "Press Start or use an arrow key")
        elif self.state == "running":
            self.status_label.config(text="Arrow keys or WASD to move  ·  Space to pause")
            self.action_button.config(text="Pause")
        elif self.state == "paused":
            self.status_label.config(text="Game paused  ·  Press Space to resume")
            self.action_button.config(text="Resume")
            self._draw_overlay("PAUSED", "Press Space or Resume")
        elif self.state == "game_over":
            self.status_label.config(text="Game over  ·  Try again!")
            self.action_button.config(text="Play Again")
            self._draw_overlay("GAME OVER", f"Final score: {self.score}  ·  Play again?")
        elif self.state == "won":
            self.status_label.config(text="You filled the board!")
            self.action_button.config(text="Play Again")
            self._draw_overlay("YOU WIN!", f"Final score: {self.score}  ·  Play again?")

    def _draw_food(self, x, y):
        padding = 5
        left = x * CELL_SIZE + padding
        top = y * CELL_SIZE + padding
        right = (x + 1) * CELL_SIZE - padding
        bottom = (y + 1) * CELL_SIZE - padding

        self.canvas.create_oval(
            left, top, right, bottom,
            fill=FOOD_COLOR,
            outline="",
        )
        self.canvas.create_oval(
            left + 4, top + 3, left + 8, top + 7,
            fill="#FFD4DA",
            outline="",
        )

    def _draw_eyes(self):
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        center_x = head_x * CELL_SIZE + CELL_SIZE // 2
        center_y = head_y * CELL_SIZE + CELL_SIZE // 2

        if dx:
            eye_x = center_x + (5 if dx > 0 else -5)
            eye_positions = [(eye_x, center_y - 4), (eye_x, center_y + 4)]
        else:
            eye_y = center_y + (5 if dy > 0 else -5)
            eye_positions = [(center_x - 4, eye_y), (center_x + 4, eye_y)]

        for x, y in eye_positions:
            self.canvas.create_oval(
                x - 1.5, y - 1.5, x + 1.5, y + 1.5,
                fill="#153322",
                outline="",
            )

    def _draw_overlay(self, title, subtitle):
        center_x = BOARD_WIDTH // 2
        center_y = BOARD_HEIGHT // 2

        self.canvas.create_rectangle(
            center_x - 185,
            center_y - 58,
            center_x + 185,
            center_y + 58,
            fill=PANEL,
            outline="#314852",
            width=1,
        )
        self.canvas.create_text(
            center_x,
            center_y - 15,
            text=title,
            font=("Segoe UI", 19, "bold"),
            fill=TEXT_COLOR,
        )
        self.canvas.create_text(
            center_x,
            center_y + 20,
            text=subtitle,
            font=("Segoe UI", 9),
            fill=MUTED_COLOR,
        )


def main():
    root = tk.Tk()
    SnakeGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()


# This code is generated by Github Copilot AI.