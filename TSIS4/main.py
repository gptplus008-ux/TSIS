import pygame
import sys
import time

from config import *
from game import GameState
import db
import settings as cfg


class Button:
    def __init__(self, rect, text, color=DARK_GREEN, text_color=WHITE, font=None):
        self.rect       = pygame.Rect(rect)
        self.text       = text
        self.color      = color
        self.hover_col  = tuple(min(255, c + 40) for c in color)
        self.text_color = text_color
        self.font       = font

    def draw(self, surface, font):
        # Батырманы экранға шығару
        f = self.font or font
        mx, my = pygame.mouse.get_pos()
        col = self.hover_col if self.rect.collidepoint(mx, my) else self.color
        pygame.draw.rect(surface, col, self.rect, border_radius=6)
        pygame.draw.rect(surface, WHITE, self.rect, 1, border_radius=6)
        txt = f.render(self.text, True, self.text_color)
        tr  = txt.get_rect(center=self.rect.center)
        surface.blit(txt, tr)

    def clicked(self, event) -> bool:
        # Батырма басылғанын тексеру
        return (event.type == pygame.MOUSEBUTTONDOWN and
                event.button == 1 and
                self.rect.collidepoint(event.pos))


def draw_title(surface, font_big, text, y=60):
    # Тақырыпты экранға шығару
    surf = font_big.render(text, True, GOLD)
    r    = surf.get_rect(centerx=WINDOW_WIDTH // 2, top=y)
    surface.blit(surf, r)


def screen_main_menu(surface, clock, fonts, db_ok: bool) -> tuple:
    # Басты меню экраны
    font_big, font_md, font_sm = fonts

    cx = WINDOW_WIDTH // 2
    btn_w, btn_h = 220, 48
    btn_play   = Button((cx - btn_w//2, 200, btn_w, btn_h), "  Play")
    btn_lb     = Button((cx - btn_w//2, 264, btn_w, btn_h), "  Leaderboard",
                        color=(60, 40, 120))
    btn_set    = Button((cx - btn_w//2, 328, btn_w, btn_h), "  Settings",
                        color=(60, 60, 60))
    btn_quit   = Button((cx - btn_w//2, 392, btn_w, btn_h), "  Quit",
                        color=(120, 30, 30))

    username   = ""
    input_active = True

    while True:
        surface.fill(DARK_GRAY)
        draw_title(surface, font_big, "  SNAKE  ")

        # Ойыншы атын енгізу
        uy = 125
        label = font_sm.render("Enter username:", True, LIGHT_GRAY)
        surface.blit(label, (cx - label.get_width()//2, uy))
        box_rect = pygame.Rect(cx - 130, uy + 24, 260, 36)
        pygame.draw.rect(surface, BLACK, box_rect, border_radius=4)
        pygame.draw.rect(surface, (GREEN if input_active else GRAY), box_rect, 2, border_radius=4)
        uname_surf = font_md.render(username + ("|" if input_active else ""), True, WHITE)
        surface.blit(uname_surf, (box_rect.x + 8, box_rect.y + 6))

        for btn in (btn_play, btn_lb, btn_set, btn_quit):
            btn.draw(surface, font_md)

        if not db_ok:
            warn = font_sm.render("DB not connected — scores won't be saved", True, ORANGE)
            surface.blit(warn, (cx - warn.get_width()//2, WINDOW_HEIGHT - 30))

        pygame.display.flip()
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit", username

            if event.type == pygame.KEYDOWN and input_active:
                if event.key == pygame.K_RETURN:
                    input_active = False
                elif event.key == pygame.K_BACKSPACE:
                    username = username[:-1]
                elif len(username) < 20 and event.unicode.isprintable():
                    username += event.unicode

            if event.type == pygame.MOUSEBUTTONDOWN:
                if box_rect.collidepoint(event.pos):
                    input_active = True

            if btn_play.clicked(event):
                return "play", username.strip() or "Player"
            if btn_lb.clicked(event):
                return "leaderboard", username.strip() or "Player"
            if btn_set.clicked(event):
                return "settings", username.strip() or "Player"
            if btn_quit.clicked(event):
                return "quit", username


def screen_game_over(surface, clock, fonts, score, level, personal_best):
    # Ойын аяқталған экран
    font_big, font_md, font_sm = fonts
    cx = WINDOW_WIDTH // 2

    btn_retry = Button((cx - 120, 380, 220, 48), "Retry")
    btn_menu  = Button((cx - 120, 440, 220, 48), "Main Menu", color=(60, 60, 60))

    while True:
        surface.fill(DARK_GRAY)
        draw_title(surface, font_big, "GAME OVER", y=80)

        lines = [
            (f"Final Score:  {score}", WHITE),
            (f"Level Reached: {level}", LIGHT_GRAY),
            (f"Personal Best: {personal_best}", GOLD),
        ]
        y = 200
        for txt, col in lines:
            s = font_md.render(txt, True, col)
            surface.blit(s, (cx - s.get_width()//2, y))
            y += 44

        for btn in (btn_retry, btn_menu):
            btn.draw(surface, font_md)

        pygame.display.flip()
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "menu"
            if btn_retry.clicked(event):
                return "retry"
            if btn_menu.clicked(event):
                return "menu"
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return "menu"


def screen_leaderboard(surface, clock, fonts):
    # Лидерлер кестесін көрсету
    font_big, font_md, font_sm = fonts
    cx   = WINDOW_WIDTH // 2
    rows = db.get_leaderboard(10)

    btn_back = Button((cx - 100, WINDOW_HEIGHT - 70, 200, 44), "Back",
                      color=(60, 60, 60))

    while True:
        surface.fill(DARK_GRAY)
        draw_title(surface, font_big, "Leaderboard")

        # Кесте тақырыптарын шығару
        hdr_y = 110
        cols_x = [60, 180, 330, 470, 570]
        headers = ["Rank", "Username", "Score", "Level", "Date"]
        for hx, hdr in zip(cols_x, headers):
            s = font_sm.render(hdr, True, GOLD)
            surface.blit(s, (hx, hdr_y))
        pygame.draw.line(surface, GRAY, (50, hdr_y + 22), (WINDOW_WIDTH - 50, hdr_y + 22))

        row_y = hdr_y + 30
        for row in rows:
            rank, uname, score, level, played_at = row
            date_str = played_at.strftime("%m/%d") if played_at else "—"
            vals = [f"#{rank}", uname[:14], str(score), str(level), date_str]
            col  = GOLD if rank == 1 else (LIGHT_GRAY if rank <= 3 else WHITE)
            for vx, val in zip(cols_x, vals):
                s = font_sm.render(val, True, col)
                surface.blit(s, (vx, row_y))
            row_y += 30

        if not rows:
            empty = font_md.render("No records yet.", True, LIGHT_GRAY)
            surface.blit(empty, (cx - empty.get_width()//2, 220))

        btn_back.draw(surface, font_md)
        pygame.display.flip()
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if btn_back.clicked(event):
                return
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return


def screen_settings(surface, clock, fonts, settings: dict) -> dict:
    # Баптаулар экраны
    font_big, font_md, font_sm = fonts
    cx = WINDOW_WIDTH // 2

    # Баптаулар көшірмесін алу
    s = dict(settings)

    # Жылан түстері тізімі
    color_presets = [
        ("Green",  [0,   200, 0]),
        ("Cyan",   [0,   200, 220]),
        ("Orange", [255, 140, 0]),
        ("Purple", [160, 0,   200]),
        ("White",  [230, 230, 230]),
        ("Red",    [220, 50,  50]),
    ]

    btn_grid   = Button((cx - 110, 220, 220, 44), "Grid: ON")
    btn_sound  = Button((cx - 110, 280, 220, 44), "Sound: OFF")
    btn_save   = Button((cx - 110, WINDOW_HEIGHT - 80, 220, 44),
                        "Save & Back", color=DARK_GREEN)

    # Түс таңдау батырмалары
    cbtns = []
    for i, (name, rgb) in enumerate(color_presets):
        bx = 60 + (i % 3) * 220
        by = 380 + (i // 3) * 56
        cbtns.append((name, rgb, pygame.Rect(bx, by, 200, 44)))

    while True:
        surface.fill(DARK_GRAY)
        draw_title(surface, font_big, "Settings")

        # Торды қосу немесе өшіру
        btn_grid.text = f"Grid: {'ON' if s['grid_overlay'] else 'OFF'}"
        btn_grid.color = DARK_GREEN if s['grid_overlay'] else (80, 80, 80)
        btn_grid.draw(surface, font_md)

        # Дыбысты қосу немесе өшіру
        btn_sound.text = f"Sound: {'ON' if s['sound'] else 'OFF'}"
        btn_sound.color = DARK_GREEN if s['sound'] else (80, 80, 80)
        btn_sound.draw(surface, font_md)

        # Жылан түсін таңдау
        lbl = font_sm.render("Snake Color:", True, LIGHT_GRAY)
        surface.blit(lbl, (cx - lbl.get_width()//2, 348))

        # Түс батырмаларын көрсету
        for name, rgb, rect in cbtns:
            selected = (s["snake_color"] == rgb)
            pygame.draw.rect(surface, tuple(rgb), rect, border_radius=6)
            border_col = WHITE if selected else GRAY
            border_w   = 3   if selected else 1
            pygame.draw.rect(surface, border_col, rect, border_w, border_radius=6)

            t = font_sm.render(name, True, BLACK if sum(rgb) > 400 else WHITE)
            surface.blit(t, (rect.x + rect.w//2 - t.get_width()//2,
                             rect.y + rect.h//2 - t.get_height()//2))

        btn_save.draw(surface, font_md)
        pygame.display.flip()
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return s

            if btn_grid.clicked(event):
                s["grid_overlay"] = not s["grid_overlay"]

            if btn_sound.clicked(event):
                s["sound"] = not s["sound"]

            if btn_save.clicked(event):
                cfg.save_settings(s)
                return s

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return s

            # Жылан түсін ауыстыру
            for name, rgb, rect in cbtns:
                if (event.type == pygame.MOUSEBUTTONDOWN and
                        event.button == 1 and rect.collidepoint(event.pos)):
                    s["snake_color"] = rgb


def main():
    pygame.init()

    # Ойын терезесін жасау
    surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Snake — TSIS 4")
    clock = pygame.time.Clock()

    # Ойын шрифттерін дайындау
    font_big = pygame.font.SysFont("Arial", 48, bold=True)
    font_md  = pygame.font.SysFont("Arial", 22, bold=True)
    font_sm  = pygame.font.SysFont("Arial", 15)
    fonts    = (font_big, font_md, font_sm)

    # Баптауларды файлдан жүктеу
    settings = cfg.load_settings()

    # Деректер базасын қосу
    db_ok = db.init_db()

    username     = "Player"
    action       = "menu"

    while True:
        # Басты менюді ашу
        if action == "menu":
            action, username = screen_main_menu(surface, clock, fonts, db_ok)

        # Ойыннан толық шығу
        if action == "quit":
            pygame.quit()
            sys.exit()

        # Лидерлер кестесін ашу
        if action == "leaderboard":
            screen_leaderboard(surface, clock, fonts)
            action = "menu"
            continue

        # Баптауларды ашу
        if action == "settings":
            settings = screen_settings(surface, clock, fonts, settings)
            action = "menu"
            continue

        # Ойын процесін бастау
        if action in ("play", "retry"):
            personal_best = db.get_personal_best(username) if db_ok else 0
            state = GameState(settings, personal_best)

            move_timer = 0.0

            running = True
            while running:
                dt = clock.tick(60) / 1000.0

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()

                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            running = False
                            action  = "menu"
                        else:
                            state.handle_key(event.key)

                # Ойын қозғалысын баяулату
                if not state.over:
                    move_interval = 1.0 / max(1, state.speed)
                    move_timer += dt

                    if move_timer >= move_interval:
                        state.update()
                        move_timer = 0.0

                # Экранды қайта сызу
                surface.fill(BLACK)
                state.draw(surface)
                pygame.display.flip()

                # Ойын біткенін тексеру
                if state.over:
                    pygame.time.wait(600)

                    # Нәтижені базаға сақтау
                    if db_ok:
                        db.save_session(username, state.score, state.level)

                    # Жаңа рекордты есептеу
                    new_best = max(personal_best, state.score)

                    result = screen_game_over(
                        surface, clock, fonts,
                        state.score, state.level, new_best
                    )

                    action  = result
                    running = False


# Бағдарламаны іске қосу
if __name__ == "__main__":
    main()