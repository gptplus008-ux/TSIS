import pygame
import random
from config import *


def rand_cell(exclude: set) -> tuple:
    # Бос клетканы кездейсоқ таңдайды
    while True:
        c = (random.randint(0, GRID_COLS - 1), random.randint(0, GRID_ROWS - 1))
        if c not in exclude:
            return c


class Food:
    # Тамақ объектісі
    POINTS   = {"normal": 10, "bonus": 30, "poison": 0}
    COLORS   = {
        "normal": FOOD_NORMAL_COLOR,
        "bonus":  FOOD_BONUS_COLOR,
        "poison": FOOD_POISON_COLOR,
    }
    TIMEOUTS = {
        "normal": None,
        "bonus":  BONUS_FOOD_TIMEOUT,
        "poison": POISON_FOOD_TIMEOUT,
    }

    def __init__(self, ftype: str, pos: tuple):
        self.type    = ftype
        self.pos     = pos
        self.spawned = pygame.time.get_ticks()
        self.timeout = self.TIMEOUTS[ftype]

    @property
    def color(self):
        return self.COLORS[self.type]

    @property
    def points(self):
        return self.POINTS[self.type]

    def is_expired(self) -> bool:
        # Уақыты біткенін тексереді
        if self.timeout is None:
            return False
        return pygame.time.get_ticks() - self.spawned > self.timeout

    def draw(self, surface):
        # Тамақты сызу
        x = self.pos[0] * CELL_SIZE
        y = self.pos[1] * CELL_SIZE
        rect = pygame.Rect(x + 2, y + 2, CELL_SIZE - 4, CELL_SIZE - 4)
        pygame.draw.rect(surface, self.color, rect, border_radius=4)


class PowerUp:
    # Бонус объектісі
    COLORS = {
        "speed":  PU_SPEED_COLOR,
        "slow":   PU_SLOW_COLOR,
        "shield": PU_SHIELD_COLOR,
    }

    def __init__(self, putype: str, pos: tuple):
        self.type    = putype
        self.pos     = pos
        self.spawned = pygame.time.get_ticks()

    @property
    def color(self):
        return self.COLORS[self.type]

    def is_expired(self) -> bool:
        # Уақыты біткенін тексереді
        return pygame.time.get_ticks() - self.spawned > POWERUP_FIELD_TIMEOUT

    def draw(self, surface, font):
        # Бонусты сызу
        x = self.pos[0] * CELL_SIZE
        y = self.pos[1] * CELL_SIZE
        rect = pygame.Rect(x + 1, y + 1, CELL_SIZE - 2, CELL_SIZE - 2)
        pygame.draw.rect(surface, self.color, rect, border_radius=5)
        pygame.draw.rect(surface, WHITE, rect, 1, border_radius=5)


class GameState:
    # Ойынның негізгі логикасы
    def __init__(self, settings, personal_best):
        self.settings = settings
        self.personal_best = personal_best

        # Змейка
        start = (GRID_COLS // 2, GRID_ROWS // 2)
        self.body = [start, (start[0]-1, start[1]), (start[0]-2, start[1])]
        self.direction = (1, 0)
        self.next_dir  = (1, 0)

        # Ұпай және деңгей
        self.score = 0
        self.level = 1
        self.food_eaten = 0
        self.speed = BASE_SPEED

        # Кедергілер
        self.obstacles = set()

        # Бонус
        self.powerup = None
        self.pu_next_spawn = pygame.time.get_ticks() + random.randint(8000, 15000)

        # Тамақтар
        self.foods = []
        self.spawn_food("normal")

        # Эффект
        self.active_effect = None
        self.effect_end = 0
        self.shield_active = False

        # Ойын бітуі
        self.over = False

    def _occupied(self):
        # Бос емес клеткалар
        occ = set(self.body)
        occ.update(self.obstacles)
        for f in self.foods:
            occ.add(f.pos)
        if self.powerup:
            occ.add(self.powerup.pos)
        return occ

    def spawn_food(self, ftype):
        # Тамақ шығару
        pos = rand_cell(self._occupied())
        self.foods.append(Food(ftype, pos))

    def handle_key(self, key):
        # Басқару
        opposites = {(1,0):(-1,0), (-1,0):(1,0), (0,1):(0,-1), (0,-1):(0,1)}
        dirs = {
            pygame.K_UP:(0,-1), pygame.K_DOWN:(0,1),
            pygame.K_LEFT:(-1,0), pygame.K_RIGHT:(1,0),
            pygame.K_w:(0,-1), pygame.K_s:(0,1),
            pygame.K_a:(-1,0), pygame.K_d:(1,0),
        }
        nd = dirs.get(key)
        if nd and nd != opposites.get(self.direction):
            self.next_dir = nd

    def update(self):
        # Ойынды жаңарту
        if self.over:
            return

        self.direction = self.next_dir

        head = (self.body[0][0] + self.direction[0],
                self.body[0][1] + self.direction[1])

        # Қабырғаға соғылу
        if not (0 <= head[0] < GRID_COLS and 0 <= head[1] < GRID_ROWS):
            self.over = True
            return

        # Өзіне соғылу
        if head in self.body:
            self.over = True
            return

        self.body.insert(0, head)

        # Тамақ жеу
        ate = False
        for f in list(self.foods):
            if head == f.pos:
                self.score += f.points
                self.foods.remove(f)
                ate = True
                self.spawn_food("normal")
                break

        if not ate:
            self.body.pop()

    def draw(self, surface):
        # Экранға сызу
        for seg in self.body:
            r = pygame.Rect(seg[0]*CELL_SIZE, seg[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(surface, GREEN, r)

        for f in self.foods:
            f.draw(surface)

        if self.powerup:
            self.powerup.draw(surface, None)