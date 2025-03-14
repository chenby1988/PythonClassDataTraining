import pygame
import random
# import matplotlib.pyplot as plt

# # 设置全局字体配置
# plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows系统中文黑体
# plt.rcParams['axes.unicode_minus'] = False    # 解决负号显示问题

# 初始化配置
pygame.init()
WIDTH, HEIGHT = 400, 600
GRID_SIZE = 30
GAME_WIDTH, GAME_HEIGHT = 10 * GRID_SIZE, 20 * GRID_SIZE
SIDE_WIDTH = WIDTH - GAME_WIDTH

# 颜色定义（深色系）
BLACK = (0, 0, 0)
GRAY = (30, 30, 30)
WHITE = (200, 200, 200)
COLORS = [
    (0, 240, 240),   # 青色 - I
    (240, 240, 0),   # 黄色 - O
    (160, 0, 240),   # 紫色 - T
    (0, 0, 240),     # 蓝色 - J
    (240, 160, 0),   # 橙色 - L
    (0, 240, 0),     # 绿色 - S
    (240, 0, 0)      # 红色 - Z
]

# 俄罗斯方块形状
SHAPES = [
    [[1, 1, 1, 1]],                      # I
    [[1, 1], [1, 1]],                    # O
    [[0, 1, 0], [1, 1, 1]],              # T
    [[1, 0, 0], [1, 1, 1]],              # J
    [[0, 0, 1], [1, 1, 1]],              # L
    [[0, 1, 1], [1, 1, 0]],              # S
    [[1, 1, 0], [0, 1, 1]]               # Z
]

class Tetris:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("极简俄罗斯方块")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('Arial', 25)
        self.reset()
        
    def reset(self):
        self.field = [[0 for _ in range(10)] for _ in range(20)]
        self.score = 0
        self.level = 1
        self.fall_speed = 30  # 初始下落速度
        self.fall_count = 0
        self.game_over = False
        
        # 修复：先生成下一个方块，然后再生成当前方块
        self.next_piece()
        self.new_piece()
    
    def new_piece(self):
        self.current = self.next
        self.current_color = self.next_color
        self.x = 3
        self.y = 0
        if self.check_collision(self.x, self.y, self.current):
            self.game_over = True
        self.next_piece()
        
    def next_piece(self):
        shape_idx = random.randint(0, len(SHAPES) - 1)
        self.next = SHAPES[shape_idx]
        self.next_color = COLORS[shape_idx]
    
    def rotate(self):
        # 从zip里得到的是元组，需要转换为列表
        rotated = [list(row) for row in zip(*reversed(self.current))]
        if not self.check_collision(self.x, self.y, rotated):
            self.current = rotated
            
    def check_collision(self, x, y, shape):
        for i, row in enumerate(shape):
            for j, cell in enumerate(row):
                if cell and (
                    x + j < 0 or x + j >= 10 or
                    y + i >= 20 or
                    (y + i >= 0 and self.field[y + i][x + j])
                ):
                    return True
        return False
    
    def freeze(self):
        for i, row in enumerate(self.current):
            for j, cell in enumerate(row):
                if cell:
                    self.field[self.y + i][self.x + j] = self.current_color
        self.clear_lines()
        self.new_piece()
    
    def clear_lines(self):
        lines = 0
        for i, row in enumerate(self.field):
            if all(row):
                lines += 1
                del self.field[i]
                self.field.insert(0, [0 for _ in range(10)])
        
        if lines:
            self.score += lines * 100
            self.level = self.score // 500 + 1
            self.fall_speed = max(6, 30 - self.level * 2)
    
    def move(self, dx, dy):
        if not self.check_collision(self.x + dx, self.y + dy, self.current):
            self.x += dx
            self.y += dy
            return True
        return False
    
    def draw(self):
        self.screen.fill(BLACK)
        
        # 绘制游戏区边框
        pygame.draw.rect(self.screen, WHITE, (0, 0, GAME_WIDTH, GAME_HEIGHT), 2)
        
        # 绘制侧边栏背景
        pygame.draw.rect(self.screen, GRAY, (GAME_WIDTH, 0, SIDE_WIDTH, HEIGHT))
        
        # 绘制已放置的方块
        for y, row in enumerate(self.field):
            for x, color in enumerate(row):
                if color:
                    pygame.draw.rect(self.screen, color, 
                                   (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE - 1, GRID_SIZE - 1))
        
        # 绘制当前下落的方块
        for i, row in enumerate(self.current):
            for j, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(self.screen, self.current_color,
                                   ((self.x + j) * GRID_SIZE, (self.y + i) * GRID_SIZE, 
                                    GRID_SIZE - 1, GRID_SIZE - 1))
        
        # 绘制下一个方块预览
        self.screen.blit(self.font.render("下一个:", True, WHITE), (GAME_WIDTH + 10, 20))
        for i, row in enumerate(self.next):
            for j, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(self.screen, self.next_color,
                                   (GAME_WIDTH + 30 + j * GRID_SIZE, 60 + i * GRID_SIZE, 
                                    GRID_SIZE - 1, GRID_SIZE - 1))
        
        # 绘制分数和等级
        self.screen.blit(self.font.render(f"分数: {self.score}", True, WHITE), 
                        (GAME_WIDTH + 10, 160))
        self.screen.blit(self.font.render(f"等级: {self.level}", True, WHITE), 
                        (GAME_WIDTH + 10, 200))
        
        # 游戏结束提示
        if self.game_over:
            self.screen.blit(self.font.render("游戏结束!", True, (255, 0, 0)), 
                            (GAME_WIDTH // 2 - 50, GAME_HEIGHT // 2 - 30))
            self.screen.blit(self.font.render("按R重新开始", True, WHITE), 
                            (GAME_WIDTH // 2 - 60, GAME_HEIGHT // 2 + 10))
        
        pygame.display.update()
        
    def run(self):
        while True:
            self.fall_count += 1
            if self.fall_count >= self.fall_speed and not self.game_over:
                self.fall_count = 0
                if not self.move(0, 1):
                    self.freeze()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r and self.game_over:
                        self.reset()
                    if not self.game_over:
                        if event.key == pygame.K_LEFT:
                            self.move(-1, 0)
                        elif event.key == pygame.K_RIGHT:
                            self.move(1, 0)
                        elif event.key == pygame.K_DOWN:
                            self.move(0, 1)
                        elif event.key == pygame.K_UP:
                            self.rotate()
                        elif event.key == pygame.K_SPACE:
                            while self.move(0, 1):
                                pass
                            self.freeze()
            
            self.draw()
            self.clock.tick(60)

if __name__ == "__main__":
    game = Tetris()
    game.run()