from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS 
import random

import pygame


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(surface=screen, color="white", center=self.position, radius=self.radius, width=LINE_WIDTH)

    def update(self, dt):
        self.position = self.position + self.velocity * dt 

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            rand_ = random.uniform(20,50)
            pos_angle = self.velocity.rotate(rand_)
            neg_angle = self.velocity.rotate(-rand_)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            pos_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            neg_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            pos_asteroid.velocity = pos_angle * 1.2
            neg_asteroid.velocity = neg_angle * 1.2


