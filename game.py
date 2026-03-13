#  Паша я для вас добавил красивые коменатрии
import arcade

# =====================
# Настройки окна
# =====================
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Игра 'Точки' для 3 игроков"
CELL_SIZE = 40  # Размер клетки сетки

# Цвета игроков (3 игрока)
PLAYER_COLORS = [arcade.color.BLUE, arcade.color.RED, arcade.color.GREEN]

LINE_COLOR = arcade.color.BLACK

# =====================
# Класс игры
# =====================
class DotGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)

        # Размер сетки в клетках
        self.grid_width = SCREEN_WIDTH // CELL_SIZE
        self.grid_height = SCREEN_HEIGHT // CELL_SIZE

        # Игровое поле: 0 = пусто, 1/2/3 = игрок
        self.grid = [[0 for _ in range(self.grid_height)] for _ in range(self.grid_width)]

        # Счет игроков
        self.scores = [0, 0, 0]  # игроки 1, 2, 3

        # Текущий игрок (1,2,3)
        self.current_player = 1

        # Список линий захвата (каждая линия = (start_coord, end_coord, player))
        self.lines = []

        # Победитель (None = игра не закончена)
        self.winner = None

    # =====================
    # Отрисовка экрана
    # =====================
    def on_draw(self):
        self.clear()

        # Рисуем точки
        for x in range(self.grid_width):
            for y in range(self.grid_height):
                cell_value = self.grid[x][y]
                screen_x = x * CELL_SIZE + CELL_SIZE // 2
                screen_y = y * CELL_SIZE + CELL_SIZE // 2
                if cell_value > 0:
                    arcade.draw_circle_filled(screen_x, screen_y, CELL_SIZE // 4, PLAYER_COLORS[cell_value - 1])

        # Рисуем линии захвата
        for line in self.lines:
            start, end, player = line
            color = PLAYER_COLORS[player - 1]
            arcade.draw_line(start[0], start[1], end[0], end[1], color, 3)

        # Отображаем счет
        for i, score in enumerate(self.scores):
            arcade.draw_text(f"Игрок {i+1}: {score}", 10, SCREEN_HEIGHT - 30 - i*30, PLAYER_COLORS[i], 16)

        # Если есть победитель, выводим сообщение
        if self.winner is not None:
            if self.winner == 0:
                msg = "Ничья!"
            else:
                msg = f"Победитель: Игрок {self.winner}!"
            arcade.draw_text(msg, SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2, arcade.color.GOLD, 24)

    # =====================
    # Клик мыши
    # =====================
    def on_mouse_press(self, x, y, button, modifiers):
        if self.winner is not None:
            return

        # Преобразуем координаты клика в индексы сетки
        grid_x = int(x // CELL_SIZE)
        grid_y = int(y // CELL_SIZE)

        # Проверяем, что клик внутри сетки
        if 0 <= grid_x < self.grid_width and 0 <= grid_y < self.grid_height:
            if self.grid[grid_x][grid_y] == 0:
                self.grid[grid_x][grid_y] = self.current_player

                # Проверяем линии
                self.check_lines(grid_x, grid_y)

                # Меняем игрока: 1 -> 2 -> 3 -> 1
                self.current_player = self.current_player % 3 + 1

    # =====================
    # Проверка линий
    # =====================
    def check_lines(self, x, y):
        player = self.grid[x][y]

        # Горизонтальные линии
        for start_x in range(self.grid_width):
            for end_x in range(start_x + 1, self.grid_width):
                if self.grid[start_x][y] == player and self.grid[end_x][y] == player:
                    if all(self.grid[i][y] != 0 for i in range(start_x + 1, end_x)):
                        start_coord = (start_x * CELL_SIZE + CELL_SIZE // 2, y * CELL_SIZE + CELL_SIZE // 2)
                        end_coord = (end_x * CELL_SIZE + CELL_SIZE // 2, y * CELL_SIZE + CELL_SIZE // 2)
                        self.lines.append((start_coord, end_coord, player))
                        self.scores[player - 1] += 1

        # Вертикальные линии
        for start_y in range(self.grid_height):
            for end_y in range(start_y + 1, self.grid_height):
                if self.grid[x][start_y] == player and self.grid[x][end_y] == player:
                    if all(self.grid[x][i] != 0 for i in range(start_y + 1, end_y)):
                        start_coord = (x * CELL_SIZE + CELL_SIZE // 2, start_y * CELL_SIZE + CELL_SIZE // 2)
                        end_coord = (x * CELL_SIZE + CELL_SIZE // 2, end_y * CELL_SIZE + CELL_SIZE // 2)
                        self.lines.append((start_coord, end_coord, player))
                        self.scores[player - 1] += 1

        self.check_winner()

    # =====================
    # Проверка победителя
    # =====================
    def check_winner(self):
        total_cells = self.grid_width * self.grid_height
        filled_cells = sum(1 for x in range(self.grid_width) for y in range(self.grid_height) if self.grid[x][y] != 0)

        if filled_cells == total_cells:
            max_score = max(self.scores)
            winners = [i+1 for i, score in enumerate(self.scores) if score == max_score]
            if len(winners) == 1:
                self.winner = winners[0]
            else:
                self.winner = 0  # Ничья

# =====================
# Запуск игры
# =====================
if __name__ == "__main__":
    game = DotGame()
    arcade.run()