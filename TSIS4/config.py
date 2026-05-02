WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

# Тор өлшемдері
CELL_SIZE = 20
GRID_COLS = (WINDOW_WIDTH - 200) // CELL_SIZE
GRID_ROWS = WINDOW_HEIGHT // CELL_SIZE

# Бүйір панель орны
SIDEBAR_X = GRID_COLS * CELL_SIZE

# Кадр жиілігі
FPS = 10

# Негізгі түстер
BLACK       = (0,   0,   0)
WHITE       = (255, 255, 255)
GRAY        = (40,  40,  40)
DARK_GRAY   = (20,  20,  20)
LIGHT_GRAY  = (180, 180, 180)
GREEN       = (0,   200, 0)
DARK_GREEN  = (0,   150, 0)
RED         = (220, 0,   0)
DARK_RED    = (120, 0,   0)
YELLOW      = (255, 220, 0)
ORANGE      = (255, 140, 0)
CYAN        = (0,   220, 220)
PURPLE      = (160, 0,   200)
BLUE        = (0,   80,  220)
BROWN       = (139, 90,  43)
GOLD        = (255, 200, 0)

# Тамақ түстері
FOOD_NORMAL_COLOR  = (0,   200, 0)
FOOD_BONUS_COLOR   = (255, 200, 0)
FOOD_SPEED_COLOR   = (0,   200, 220)
FOOD_POISON_COLOR  = (120, 0,   0)

# Бонус түстері
PU_SPEED_COLOR  = (255, 100, 0)
PU_SLOW_COLOR   = (100, 100, 255)
PU_SHIELD_COLOR = (0,   255, 180)

# Кедергі түсі
OBSTACLE_COLOR = (100, 80, 60)

# Деңгей параметрлері
FOOD_PER_LEVEL   = 5
BASE_SPEED       = 8
SPEED_INCREMENT  = 1

# Тамақ уақыты
BONUS_FOOD_TIMEOUT = 7000
POISON_FOOD_TIMEOUT = 8000

# Бонус уақыты
POWERUP_FIELD_TIMEOUT = 8000
POWERUP_EFFECT_DURATION = 5000

# Кедергі саны
OBSTACLE_BLOCKS_PER_LEVEL = 4