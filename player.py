import pygame

from shot import Shot
from circleshape import CircleShape
from constants import LINE_WIDTH, PLAYER_RADIUS, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, SHOT_RADIUS, PLAYER_SHOOT_COOLDOWN



class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x,y, PLAYER_RADIUS)
        self.rotation = 0
        self.x = x
        self.y = y
        self.timer = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, color="white", points=self.triangle(), width=LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt 

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_h]:
            self.rotate(dt)

        if keys[pygame.K_l]:
            self.rotate(-dt)

        if keys[pygame.K_j]:
            self.move(-dt)

        if keys[pygame.K_k]:
            self.move(dt)
        
        if keys[pygame.K_SPACE]:
            if self.timer > 0:
                self.timer-= dt
            else:
                self.shoot()
                self.timer = PLAYER_SHOOT_COOLDOWN



    def shoot(self):
        s = Shot(self.position.x, self.position.y, radius=SHOT_RADIUS)
        s.velocity = pygame.Vector2(0, 1).rotate(self.rotation)
        s.velocity = s.velocity * PLAYER_SHOOT_SPEED



    def move(self, dt):
        rotated_vector = pygame.Vector2(0, 1).rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

