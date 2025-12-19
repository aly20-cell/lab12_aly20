"""
Program Name: Lab12_aly20.py
Author: Aly
Purpose: Lab 12 game where the spaceship starts on the left border,
         moves up and down, and fires projectiles toward the center.
Date: December 19, 2025
"""

import pygame
import sys
import settings

# -------------------------------
# Initialize pygame
# -------------------------------
pygame.init()

screen = pygame.display.set_mode(
    (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT)
)
pygame.display.set_caption("Lab 12 - Repositioned Spaceship")

clock = pygame.time.Clock()

# -------------------------------
# Spaceship setup
# -------------------------------
ship_x = settings.SHIP_START_X
ship_y = settings.SCREEN_HEIGHT // 2 - settings.SHIP_HEIGHT // 2

projectiles = []

# -------------------------------
# Main game loop
# -------------------------------
running = True
while running:
    clock.tick(settings.FPS)
    screen.fill(settings.BLACK)

    # ---------------------------
    # Event handling
    # ---------------------------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                projectile_x = ship_x + settings.SHIP_WIDTH
                projectile_y = (
                    ship_y
                    + settings.SHIP_HEIGHT // 2
                    - settings.PROJECTILE_HEIGHT // 2
                )
                projectiles.append(
                    pygame.Rect(
                        projectile_x,
                        projectile_y,
                        settings.PROJECTILE_WIDTH,
                        settings.PROJECTILE_HEIGHT,
                    )
                )

    # ---------------------------
    # Movement
    # ---------------------------
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and ship_y > 0:
        ship_y -= settings.SHIP_SPEED
    if keys[pygame.K_s] and ship_y < settings.SCREEN_HEIGHT - settings.SHIP_HEIGHT:
        ship_y += settings.SHIP_SPEED

    # ---------------------------
    # Draw spaceship
    # ---------------------------
    ship = pygame.Rect(
        ship_x,
        ship_y,
        settings.SHIP_WIDTH,
        settings.SHIP_HEIGHT,
    )
    pygame.draw.rect(screen, settings.WHITE, ship)

    # Nose of ship (facing right)
    pygame.draw.polygon(
        screen,
        settings.WHITE,
        [
            (ship_x + settings.SHIP_WIDTH, ship_y),
            (ship_x + settings.SHIP_WIDTH + 15, ship_y + settings.SHIP_HEIGHT // 2),
            (ship_x + settings.SHIP_WIDTH, ship_y + settings.SHIP_HEIGHT),
        ],
    )

    # ---------------------------
    # Projectiles
    # ---------------------------
    for projectile in projectiles[:]:
        projectile.x += settings.PROJECTILE_SPEED
        if projectile.x > settings.SCREEN_WIDTH:
            projectiles.remove(projectile)
        else:
            pygame.draw.rect(screen, settings.WHITE, projectile)

    pygame.display.flip()