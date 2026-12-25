"""Μάθημα επανάληψης Μ9–Μ12 — Το πρόγραμμα από το οποίο ξεκινά η 1η ώρα.

Ο παίκτης κινείται δεξιά και αριστερά, αλλά βγαίνει από το παράθυρο. Το αστέρι φαίνεται, αλλά μένει ακίνητο.
Οι σταθερές της ζώνης 1 και τα εργαλεία της ζώνης 2 είναι έτοιμα και για τις τρεις ώρες. Τα πλήκτρα P (παύση) και N (ένα καρέ) δουλεύουν από την αρχή.
"""
import random

import pygame

pygame.init()

# ===== 1. ΡΥΘΜΙΣΕΙΣ: οι σταθερές. Εδώ αλλάζεις μεγέθη, χρώματα και ταχύτητες =====
WIDTH = 640
HEIGHT = 480
HUD_HEIGHT = 60            # πάνω από τη γραμμή αυτή είναι ο χώρος των κειμένων
SIZE = 60
SPEED = 5                  # pixel ανά καρέ για τον παίκτη
STAR_SIZE = 30
STAR_SPEED = 4             # pixel ανά καρέ για κάθε αστέρι
POINTS = 10                # οι πόντοι για κάθε αστέρι που πιάνεται
LIVES = 3                  # οι ζωές με τις οποίες ξεκινά ο παίκτης
START_STARS = 3            # όσα αστέρια έχει η λίστα στην αρχή
NEW_STAR_EVERY = 50        # κάθε τόσους πόντους προστίθεται ένα αστέρι
MAX_STARS = 6              # τα περισσότερα αστέρια που μπορεί να έχει η λίστα

BACKGROUND = (25, 35, 60)
GREEN = (90, 220, 150)
YELLOW = (250, 220, 90)
WHITE = (245, 245, 245)
GREY = (120, 130, 150)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Μάθημα επανάληψης Μ9–Μ12: πιάσε τα αστέρια")
font = pygame.font.Font(None, 32)
small_font = pygame.font.Font(None, 28)
title_font = pygame.font.Font(None, 64)
clock = pygame.time.Clock()


# ===== 2. ΕΡΓΑΛΕΙΑ: έτοιμες συναρτήσεις. Μην τις πειράξεις =====
def make_player():
    """Φτιάχνει το ορθογώνιο του παίκτη, κάτω στη μέση του παραθύρου."""
    return pygame.Rect(WIDTH // 2 - SIZE // 2, HEIGHT - SIZE, SIZE, SIZE)


def make_star():
    """Φτιάχνει ένα νέο αστέρι σε τυχαία θέση, στο πάνω μισό του χώρου του παιχνιδιού."""
    return pygame.Rect(random.randint(0, WIDTH - STAR_SIZE), random.randint(HUD_HEIGHT, 240), STAR_SIZE, STAR_SIZE)


def draw_text(surface, font, text, color, position):
    """Ζωγραφίζει το κείμενο, με την πάνω αριστερή γωνία του στο position."""
    image = font.render(text, True, color)
    surface.blit(image, position)


def draw_centered_text(surface, font, text, color, center):
    """Ζωγραφίζει το κείμενο, με το κέντρο του στο center."""
    image = font.render(text, True, color)
    surface.blit(image, image.get_rect(center=center))


def draw_watch(surface, font, lines):
    """Δείχνει κάτω αριστερά τις τιμές που παρακολουθούμε (λίστα από ζεύγη όνομα-τιμή) και πάνω δεξιά τα πλήκτρα του βοηθού."""
    hint = font.render("P: παύση    N: ένα καρέ", True, GREY)
    surface.blit(hint, (WIDTH - hint.get_width() - 10, 8))
    y = HEIGHT - 28 * len(lines) - 6
    for name, value in lines:
        image = font.render(f"{name} = {value}", True, WHITE)
        surface.blit(image, (10, y))
        y += 28


# ===== 3. ΔΕΔΟΜΕΝΑ: οι μεταβλητές που αλλάζουν όσο τρέχει το παιχνίδι =====
player = make_player()
star = pygame.Rect(305, 100, STAR_SIZE, STAR_SIZE)
frame = 0
paused = False             # True: το πρόγραμμα ξεκινά σταματημένο και προχωρά με το N
step_once = False

running = True
while running:
    # ===== 4. Ο ΒΡΟΧΟΣ: ένα καρέ σε κάθε επανάληψη =====
    # ----- Α. ΣΥΜΒΑΝΤΑ: τι έκανε ο παίκτης -----
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                paused = not paused
            elif event.key == pygame.K_n:
                step_once = True
    keys = pygame.key.get_pressed()       # ποια πλήκτρα κρατιούνται πατημένα αυτή τη στιγμή

    # ----- Β. ΕΝΗΜΕΡΩΣΗ: αλλάζουμε τα δεδομένα -----
    if not paused or step_once:
        frame += 1
        if keys[pygame.K_LEFT]:
            player.x -= SPEED
        if keys[pygame.K_RIGHT]:
            player.x += SPEED
        # 1η ώρα: εδώ γράφεις τα όρια του παίκτη και τους κανόνες του αστεριού
    step_once = False

    # ----- Γ. ΣΧΕΔΙΑΣΗ: ζωγραφίζουμε τα δεδομένα -----
    screen.fill(BACKGROUND)
    pygame.draw.line(screen, GREY, (0, HUD_HEIGHT), (WIDTH, HUD_HEIGHT), 2)
    pygame.draw.circle(screen, YELLOW, star.center, STAR_SIZE // 2)
    pygame.draw.rect(screen, GREEN, player)
    draw_watch(screen, small_font, [("frame", frame), ("player.x", player.x), ("star.y", star.y)])
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
