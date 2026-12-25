"""Επαναληπτικό Μ9–Μ12 — Το πρόγραμμα από το οποίο ξεκινά το Θέμα 2 του τεστ.

Ο παίκτης φαίνεται, αλλά δεν κινείται. Οι σταθερές της ζώνης 1 και τα εργαλεία της ζώνης 2 είναι έτοιμα για όλα τα θέματα: τα χρησιμοποιείς και δεν τα αλλάζεις.
Τα πλήκτρα P (παύση) και N (ένα καρέ) δουλεύουν από την αρχή.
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
COIN_SIZE = 30
COIN_SPEED = 4             # pixel ανά καρέ για κάθε κέρμα, στην αρχή του παιχνιδιού
MAX_COIN_SPEED = 8         # η μεγαλύτερη ταχύτητα που μπορεί να έχει ένα κέρμα
LIVES = 3                  # οι ζωές με τις οποίες ξεκινά ο παίκτης

BACKGROUND = (25, 35, 60)
GREEN = (90, 220, 150)
YELLOW = (250, 220, 90)
WHITE = (245, 245, 245)
GREY = (120, 130, 150)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Επαναληπτικό Μ9–Μ12: μάζεψε τα κέρματα")
font = pygame.font.Font(None, 32)
small_font = pygame.font.Font(None, 28)
title_font = pygame.font.Font(None, 64)
clock = pygame.time.Clock()


# ===== 2. ΕΡΓΑΛΕΙΑ: έτοιμες συναρτήσεις. Μην τις πειράξεις =====
def place_coin(coin):
    """Βάζει το κέρμα στο δεξί άκρο του παραθύρου, σε τυχαίο ύψος. Αλλάζει το ίδιο το Rect που της δίνεις."""
    coin.x = WIDTH - coin.width
    coin.y = random.randint(HUD_HEIGHT, HEIGHT - coin.height)


def make_player():
    """Φτιάχνει το ορθογώνιο του παίκτη, αριστερά στη μέση του χώρου του παιχνιδιού."""
    return pygame.Rect(20, 240, SIZE, SIZE)


def make_coins():
    """Φτιάχνει τη λίστα με τα τρία κέρματα της αρχής."""
    return [
        pygame.Rect(610, 100, COIN_SIZE, COIN_SIZE),
        pygame.Rect(410, 180, COIN_SIZE, COIN_SIZE),
        pygame.Rect(210, 400, COIN_SIZE, COIN_SIZE),
    ]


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
        # Θέμα 2: εδώ γράφεις την κίνηση, τα όρια και τους κανόνες του κέρματος
    step_once = False

    # ----- Γ. ΣΧΕΔΙΑΣΗ: ζωγραφίζουμε τα δεδομένα -----
    screen.fill(BACKGROUND)
    pygame.draw.line(screen, GREY, (0, HUD_HEIGHT), (WIDTH, HUD_HEIGHT), 2)
    pygame.draw.rect(screen, GREEN, player)
    draw_watch(screen, small_font, [("frame", frame), ("player.x", player.x), ("player.y", player.y)])
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
