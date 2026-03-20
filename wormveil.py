#!/usr/bin/env python3

# MIT License

# Copyright (c) 2026 Louis Phoenix (ShRP69) <shrp69@proton.me>

# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:

# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.

# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

import pygame
import random
import math

pygame.init()

info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w, info.current_h

screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption("Black Hole")

CENTER_X, CENTER_Y = WIDTH // 2, HEIGHT // 2

NUM_STARS = 2000
NUM_RINGS = 30

MAX_RADIUS = math.hypot(CENTER_X, CENTER_Y)

current_color = (255, 0, 255)

def change_color(key):
    return {
        pygame.K_b: (0, 0, 255),
        pygame.K_c: (0, 255, 255),
        pygame.K_d: (110, 75, 38),
        pygame.K_e: (255, 121, 77),
        pygame.K_f: (246, 74, 138),
        pygame.K_g: (0, 255, 0),
        pygame.K_h: (223, 115, 255),
        pygame.K_r: (255, 0, 0),
        pygame.K_w: (255, 255, 255),
        pygame.K_y: (255, 255, 0),
        pygame.K_m: (255, 0, 255),
        pygame.K_o: (128, 128, 0),
        pygame.K_t: (0, 128, 128),
    }.get(key, None)

class Star:
    def __init__(self):
        self.reset()

    def reset(self):
        angle = random.uniform(0, 2 * math.pi)

        t = random.random() ** 0.5
        ring = int(t * NUM_RINGS)

        base_radius = (ring / NUM_RINGS) * MAX_RADIUS

        radius = base_radius + random.uniform(-30, 30)

        self.x = CENTER_X + math.cos(angle) * radius
        self.y = CENTER_Y + math.sin(angle) * radius

        dx = CENTER_X - self.x
        dy = CENTER_Y - self.y
        dist = math.hypot(dx, dy)

        dx /= dist
        dy /= dist

        speed = random.uniform(1.8, 3.0)
        self.vx = -dy * speed
        self.vy = dx * speed

        self.brightness = random.randint(150, 255)

    def update(self):
        dx = CENTER_X - self.x
        dy = CENTER_Y - self.y
        dist = math.hypot(dx, dy) + 0.0001

        t = dist / MAX_RADIUS

        force = (800 * (1 - t)) / (dist * dist)
        self.vx += dx / dist * force
        self.vy += dy / dist * force

        spiral_strength = 0.04 * (1 - t)
        self.vx += dx / dist * spiral_strength
        self.vy += dy / dist * spiral_strength

        orbit_boost = 0.002 * t
        self.vx += -dy * orbit_boost
        self.vy += dx * orbit_boost

        self.vx *= 0.999
        self.vy *= 0.999

        self.x += self.vx
        self.y += self.vy

        if dist < 20 or self.x < 0 or self.x > WIDTH or self.y < 0 or self.y > HEIGHT:
            self.reset()

    def draw(self, surface):
        factor = self.brightness / 255
        color = (
            int(current_color[0] * factor),
            int(current_color[1] * factor),
            int(current_color[2] * factor),
        )

        pygame.draw.circle(
            surface,
            color,
            (int(self.x), int(self.y)),
            1
        )

stars = [Star() for _ in range(NUM_STARS)]

clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60)

    fade = pygame.Surface((WIDTH, HEIGHT))
    fade.set_alpha(25)
    fade.fill((0, 0, 0))
    screen.blit(fade, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            new_color = change_color(event.key)
            if new_color:
                current_color = new_color

    for star in stars:
        star.update()
        star.draw(screen)

    pygame.draw.circle(screen, (0, 0, 0), (CENTER_X, CENTER_Y), 25)

    pygame.display.flip()

pygame.quit()
