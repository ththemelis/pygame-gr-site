"""Επαναληπτικό Μ9–Μ12, Στάδιο 2 — ο παίκτης πιάνει το κέρμα και κερδίζει έναν πόντο.

Συμπλήρωσε τα τρία κενά (____).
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
COIN_SPEED = 4             # pixel ανά καρέ για κάθε κέρμα

BACKGROUND = (25, 35, 60)
GREEN = (90, 220, 150)
YELLOW = (250, 220, 90)
WHITE = (245, 245, 245)
GREY = (120, 130, 150)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Επαναληπτικό Μ9–Μ12: μάζεψε τα κέρματα")
font = pygame.font.Font(None, 32)
small_font = pygame.font.Font(None, 28)
clock = pygame.time.Clock()


# ===== 2. ΕΡΓΑΛΕΙΑ: έτοιμες συναρτήσεις. Μην τις πειράξεις =====
def place_coin(coin):
    """Βάζει το κέρμα στο δεξί άκρο του παραθύρου, σε τυχαίο ύψος. Αλλάζει το ίδιο το Rect που της δίνεις."""
    coin.x = WIDTH - coin.width
    coin.y = random.randint(HUD_HEIGHT, HEIGHT - coin.height)


def make_player():
    """Φτιάχνει το ορθογώνιο του παίκτη, αριστερά στη μέση του χώρου του παιχνιδιού."""
    return pygame.Rect(20, 240, SIZE, SIZE)


def draw_text(surface, font, text, color, position):
    """Ζωγραφίζει το κείμενο, με την πάνω αριστερή γωνία του στο position."""
    image = font.render(text, True, color)
    surface.blit(image, position)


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
coin = pygame.Rect(610, 255, COIN_SIZE, COIN_SIZE)
score = 0
touching = False           # True: ο παίκτης ακουμπά το κέρμα σε αυτό το καρέ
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
        if keys[pygame.K_UP]:
            player.y -= SPEED
        if keys[pygame.K_DOWN]:
            player.y += SPEED
        # όρια: αν ένα άκρο του παίκτη ξεπεράσει ένα όριο, τον βάζουμε ακριβώς πάνω στο όριο
        if player.left < 0:
            player.left = 0
        if player.right > WIDTH:
            player.right = WIDTH
        if player.top < HUD_HEIGHT:
            player.top = HUD_HEIGHT
        if player.bottom > HEIGHT:
            player.bottom = HEIGHT
        # το κέρμα πηγαίνει προς τα αριστερά· αν βγει ολόκληρο από το παράθυρο, ξαναμπαίνει από δεξιά
        coin.x -= COIN_SPEED
        if coin.right < 0:
            place_coin(coin)
        # σύλληψη: αν ο παίκτης ακουμπά το κέρμα, το κέρμα ξαναμπαίνει από δεξιά και το σκορ αυξάνεται
        # TODO 1: η μέθοδος που ρωτά αν δύο ορθογώνια επικαλύπτονται
        touching = player.____(coin)
        if touching:
            # TODO 2: ποιο ορθογώνιο ξαναμπαίνει από δεξιά;
            place_coin(____)
            # TODO 3: το σκορ αυξάνεται κατά έναν πόντο
            score ____ 1
        step_once = False

    # ----- Γ. ΣΧΕΔΙΑΣΗ: ζωγραφίζουμε τα δεδομένα -----
    screen.fill(BACKGROUND)
    pygame.draw.line(screen, GREY, (0, HUD_HEIGHT), (WIDTH, HUD_HEIGHT), 2)
    draw_text(screen, font, f"Σκορ: {score}", WHITE, (20, 30))
    pygame.draw.circle(screen, YELLOW, coin.center, COIN_SIZE // 2)
    pygame.draw.rect(screen, GREEN, player)
    draw_watch(screen, small_font, [("frame", frame), ("coin.x", coin.x), ("touching", touching), ("score", score)])
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
