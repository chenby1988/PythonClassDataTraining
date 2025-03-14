# import pygame
# import random
# # import matplotlib.pyplot as plt

# # # 设置全局字体配置
# # plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows系统中文黑体
# # plt.rcParams['axes.unicode_minus'] = False    # 解决负号显示问题

# # 初始化配置
# pygame.init()
# WIDTH, HEIGHT = 400, 600
# GRID_SIZE = 30
# GAME_WIDTH, GAME_HEIGHT = 10 * GRID_SIZE, 20 * GRID_SIZE
# SIDE_WIDTH = WIDTH - GAME_WIDTH

# # 颜色定义（深色系）
# BLACK = (0, 0, 0)
# GRAY = (30, 30, 30)
# WHITE = (200, 200, 200)
# COLORS = [
#     (0, 240, 240),   # 青色 - I
#     (240, 240, 0),   # 黄色 - O
#     (160, 0, 240),   # 紫色 - T
#     (0, 0, 240),     # 蓝色 - J
#     (240, 160, 0),   # 橙色 - L
#     (0, 240, 0),     # 绿色 - S
#     (240, 0, 0)      # 红色 - Z
# ]

# # 俄罗斯方块形状
# SHAPES = [
#     [[1, 1, 1, 1]],                      # I
#     [[1, 1], [1, 1]],                    # O
#     [[0, 1, 0], [1, 1, 1]],              # T
#     [[1, 0, 0], [1, 1, 1]],              # J
#     [[0, 0, 1], [1, 1, 1]],              # L
#     [[0, 1, 1], [1, 1, 0]],              # S
#     [[1, 1, 0], [0, 1, 1]]               # Z
# ]

# class Tetris:
#     def __init__(self):
#         self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
#         pygame.display.set_caption("极简俄罗斯方块")
#         self.clock = pygame.time.Clock()
#         self.font = pygame.font.SysFont('Arial', 25)
#         self.reset()
        
#     def reset(self):
#         self.field = [[0 for _ in range(10)] for _ in range(20)]
#         self.score = 0
#         self.level = 1
#         self.fall_speed = 30  # 初始下落速度
#         self.fall_count = 0
#         self.game_over = False
        
#         # 修复：先生成下一个方块，然后再生成当前方块
#         self.next_piece()
#         self.new_piece()
    
#     def new_piece(self):
#         self.current = self.next
#         self.current_color = self.next_color
#         self.x = 3
#         self.y = 0
#         if self.check_collision(self.x, self.y, self.current):
#             self.game_over = True
#         self.next_piece()
        
#     def next_piece(self):
#         shape_idx = random.randint(0, len(SHAPES) - 1)
#         self.next = SHAPES[shape_idx]
#         self.next_color = COLORS[shape_idx]
    
#     def rotate(self):
#         # 从zip里得到的是元组，需要转换为列表
#         rotated = [list(row) for row in zip(*reversed(self.current))]
#         if not self.check_collision(self.x, self.y, rotated):
#             self.current = rotated
            
#     def check_collision(self, x, y, shape):
#         for i, row in enumerate(shape):
#             for j, cell in enumerate(row):
#                 if cell and (
#                     x + j < 0 or x + j >= 10 or
#                     y + i >= 20 or
#                     (y + i >= 0 and self.field[y + i][x + j])
#                 ):
#                     return True
#         return False
    
#     def freeze(self):
#         for i, row in enumerate(self.current):
#             for j, cell in enumerate(row):
#                 if cell:
#                     self.field[self.y + i][self.x + j] = self.current_color
#         self.clear_lines()
#         self.new_piece()
    
#     def clear_lines(self):
#         lines = 0
#         for i, row in enumerate(self.field):
#             if all(row):
#                 lines += 1
#                 del self.field[i]
#                 self.field.insert(0, [0 for _ in range(10)])
        
#         if lines:
#             self.score += lines * 100
#             self.level = self.score // 500 + 1
#             self.fall_speed = max(6, 30 - self.level * 2)
    
#     def move(self, dx, dy):
#         if not self.check_collision(self.x + dx, self.y + dy, self.current):
#             self.x += dx
#             self.y += dy
#             return True
#         return False
    
#     def draw(self):
#         self.screen.fill(BLACK)
        
#         # 绘制游戏区边框
#         pygame.draw.rect(self.screen, WHITE, (0, 0, GAME_WIDTH, GAME_HEIGHT), 2)
        
#         # 绘制侧边栏背景
#         pygame.draw.rect(self.screen, GRAY, (GAME_WIDTH, 0, SIDE_WIDTH, HEIGHT))
        
#         # 绘制已放置的方块
#         for y, row in enumerate(self.field):
#             for x, color in enumerate(row):
#                 if color:
#                     pygame.draw.rect(self.screen, color, 
#                                    (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE - 1, GRID_SIZE - 1))
        
#         # 绘制当前下落的方块
#         for i, row in enumerate(self.current):
#             for j, cell in enumerate(row):
#                 if cell:
#                     pygame.draw.rect(self.screen, self.current_color,
#                                    ((self.x + j) * GRID_SIZE, (self.y + i) * GRID_SIZE, 
#                                     GRID_SIZE - 1, GRID_SIZE - 1))
        
#         # 绘制下一个方块预览
#         self.screen.blit(self.font.render("下一个:", True, WHITE), (GAME_WIDTH + 10, 20))
#         for i, row in enumerate(self.next):
#             for j, cell in enumerate(row):
#                 if cell:
#                     pygame.draw.rect(self.screen, self.next_color,
#                                    (GAME_WIDTH + 30 + j * GRID_SIZE, 60 + i * GRID_SIZE, 
#                                     GRID_SIZE - 1, GRID_SIZE - 1))
        
#         # 绘制分数和等级
#         self.screen.blit(self.font.render(f"分数: {self.score}", True, WHITE), 
#                         (GAME_WIDTH + 10, 160))
#         self.screen.blit(self.font.render(f"等级: {self.level}", True, WHITE), 
#                         (GAME_WIDTH + 10, 200))
        
#         # 游戏结束提示
#         if self.game_over:
#             self.screen.blit(self.font.render("游戏结束!", True, (255, 0, 0)), 
#                             (GAME_WIDTH // 2 - 50, GAME_HEIGHT // 2 - 30))
#             self.screen.blit(self.font.render("按R重新开始", True, WHITE), 
#                             (GAME_WIDTH // 2 - 60, GAME_HEIGHT // 2 + 10))
        
#         pygame.display.update()
        
#     def run(self):
#         while True:
#             self.fall_count += 1
#             if self.fall_count >= self.fall_speed and not self.game_over:
#                 self.fall_count = 0
#                 if not self.move(0, 1):
#                     self.freeze()
            
#             for event in pygame.event.get():
#                 if event.type == pygame.QUIT:
#                     pygame.quit()
#                     return
                
#                 if event.type == pygame.KEYDOWN:
#                     if event.key == pygame.K_r and self.game_over:
#                         self.reset()
#                     if not self.game_over:
#                         if event.key == pygame.K_LEFT:
#                             self.move(-1, 0)
#                         elif event.key == pygame.K_RIGHT:
#                             self.move(1, 0)
#                         elif event.key == pygame.K_DOWN:
#                             self.move(0, 1)
#                         elif event.key == pygame.K_UP:
#                             self.rotate()
#                         elif event.key == pygame.K_SPACE:
#                             while self.move(0, 1):
#                                 pass
#                             self.freeze()
            
#             self.draw()
#             self.clock.tick(60)

# if __name__ == "__main__":
#     game = Tetris()
#     game.run()


import pygame
import random
import os

# 初始化配置
pygame.init()
WIDTH, HEIGHT = 450, 600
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
        
        # 尝试加载中文字体
        self.font = self.get_chinese_font(25)
        
        self.reset()
    
    def get_chinese_font(self, size):
        """尝试获取支持中文的字体"""
        # 尝试常见的中文字体
        font_names = [
            'SimHei',           # 黑体
            'Microsoft YaHei',  # 微软雅黑
            'SimSun',           # 宋体
            'NSimSun',          # 新宋体
            'FangSong',         # 仿宋
            'KaiTi',            # 楷体
            'STHeiti',          # 华文黑体
            'STKaiti',          # 华文楷体
            'STSong',           # 华文宋体
            'STFangsong',       # 华文仿宋
            'Arial Unicode MS'  # 通用Unicode字体
        ]
        
        # 首先尝试从系统字体中查找中文字体
        available_font = None
        for font_name in font_names:
            if font_name in pygame.font.get_fonts():
                available_font = pygame.font.SysFont(font_name, size)
                print(f"使用系统字体: {font_name}")
                break
        
        # 如果系统字体不可用，尝试从常见位置加载字体文件
        if available_font is None:
            font_paths = [
                # Windows 字体路径
                "C:/Windows/Fonts/simhei.ttf",         # 黑体
                "C:/Windows/Fonts/msyh.ttc",           # 微软雅黑
                "C:/Windows/Fonts/simsun.ttc",         # 宋体
                # Linux 字体路径
                "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
                "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
                # macOS 字体路径
                "/System/Library/Fonts/PingFang.ttc",  # 苹方
                "/Library/Fonts/Arial Unicode.ttf"     # Arial Unicode
            ]
            
            for font_path in font_paths:
                if os.path.exists(font_path):
                    try:
                        available_font = pygame.font.Font(font_path, size)
                        print(f"使用字体文件: {font_path}")
                        break
                    except:
                        pass
        
        # 如果依然无法找到中文字体，使用默认字体并打印警告
        if available_font is None:
            print("警告: 无法找到支持中文的字体，文字可能无法正确显示")
            available_font = pygame.font.Font(None, size)  # 使用默认字体
            
        return available_font
        
    def reset(self):
        self.field = [[0 for _ in range(10)] for _ in range(20)]
        self.score = 0
        self.level = 1
        self.fall_speed = 30  # 初始下落速度
        self.fall_count = 0
        self.game_over = False
        
        # 先生成下一个方块，然后再生成当前方块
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
            game_over_text = self.font.render("游戏结束!", True, (255, 0, 0))
            restart_text = self.font.render("按R重新开始", True, WHITE)
            self.screen.blit(game_over_text, 
                           (GAME_WIDTH // 2 - game_over_text.get_width() // 2, GAME_HEIGHT // 2 - 30))
            self.screen.blit(restart_text, 
                           (GAME_WIDTH // 2 - restart_text.get_width() // 2, GAME_HEIGHT // 2 + 10))
        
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