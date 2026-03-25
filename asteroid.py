from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event
import pygame
import random

class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity*dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")

        self.random_angle_mod = random.uniform(20, 50)
        self.vec_1 = self.velocity
        self.vec_2 = self.velocity
        self.new_rad = self.radius - ASTEROID_MIN_RADIUS

        self.rotated_vec_1 = self.vec_1.rotate(self.random_angle_mod)
        self.rotated_vec_2 = self.vec_2.rotate(-self.random_angle_mod)

        split1 = Asteroid(self.position.x, self.position.y, self.new_rad)
        split2 = Asteroid(self.position.x, self.position.y, self.new_rad)

        split1.velocity = self.rotated_vec_1*1.2
        split2.velocity = self.rotated_vec_2*1.2


      
