"""Επαναληπτικό Μ9–Μ12, Στάδιο 4 — νέο παιχνίδι με τα δεδομένα στην αρχή τους και ρεκόρ που δεν μικραίνει.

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
coins = make_coins()
score = 0
lives = LIVES
best = 0                   # το ρεκόρ: το μεγαλύτερο σκορ που έγινε από τότε που άνοιξε το πρόγραμμα
state = "menu"             # η κατάσταση του παιχνιδιού: "menu", "playing" ή "game over"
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
            elif state == "menu" and event.key == pygame.K_SPACE:
                state = "playing"
            elif state == "game over" and event.key == pygame.K_SPACE:
                # νέο παιχνίδι: τα δεδομένα ξαναγυρίζουν στην αρχική τους τιμή και ξαναφαίνεται το μενού
                player = make_player()
                # TODO 1: μια καινούργια λίστα με τα τρία κέρματα της αρχής (έτοιμη συνάρτηση της ζώνης 2)
                coins = ____
                score = 0
                # TODO 2: οι ζωές ξαναγυρίζουν στην αρχική τους τιμή
                lives = ____
                state = "menu"
    keys = pygame.key.get_pressed()       # ποια πλήκτρα κρατιούνται πατημένα αυτή τη στιγμή

    # ----- Β. ΕΝΗΜΕΡΩΣΗ: αλλάζουμε τα δεδομένα -----
    if (not paused or step_once) and state == "playing":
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
        # ο ίδιος κανόνας για κάθε κέρμα της λίστας
        for coin in coins:
            coin.x -= COIN_SPEED
            if coin.right < 0:
                place_coin(coin)
                lives -= 1
            if player.colliderect(coin):
                place_coin(coin)
                score += 1
        # όταν οι ζωές τελειώσουν, το παιχνίδι τελειώνει και ίσως έχουμε νέο ρεκόρ
        if lives <= 0:
            # TODO 3: με ποια μεταβλητή συγκρίνουμε το σκορ, για να μη μικραίνει το ρεκόρ;
            if score > ____:
                best = score
            state = "game over"
    step_once = False

    # ----- Γ. ΣΧΕΔΙΑΣΗ: ζωγραφίζουμε τα δεδομένα -----
    screen.fill(BACKGROUND)
    if state == "menu":
        draw_centered_text(screen, title_font, "Μάζεψε τα κέρματα", YELLOW, (WIDTH // 2, 150))
        draw_centered_text(screen, font, "Πάτα SPACE για να ξεκινήσεις", WHITE, (WIDTH // 2, 240))
        draw_centered_text(screen, font, f"Ρεκόρ: {best}", WHITE, (WIDTH // 2, 290))
    else:
        pygame.draw.line(screen, GREY, (0, HUD_HEIGHT), (WIDTH, HUD_HEIGHT), 2)
        draw_text(screen, font, f"Σκορ: {score}", WHITE, (20, 30))
        draw_text(screen, font, f"Ζωές: {lives}", WHITE, (220, 30))
        for coin in coins:
            pygame.draw.circle(screen, YELLOW, coin.center, COIN_SIZE // 2)
        pygame.draw.rect(screen, GREEN, player)
        if state == "game over":
            draw_centered_text(screen, font, "Τέλος παιχνιδιού", WHITE, (WIDTH // 2, HEIGHT // 2 - 40))
            draw_centered_text(screen, font, f"Τελικό σκορ: {score}", YELLOW, (WIDTH // 2, HEIGHT // 2))
            draw_centered_text(screen, font, f"Ρεκόρ: {best}", WHITE, (WIDTH // 2, HEIGHT // 2 + 40))
            draw_centered_text(screen, font, "Πάτα SPACE για το μενού", WHITE, (WIDTH // 2, HEIGHT // 2 + 80))
    draw_watch(screen, small_font, [("frame", frame), ("state", state), ("score", score), ("lives", lives), ("best", best)])
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
