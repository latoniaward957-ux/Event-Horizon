import math
import random
import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Event Horizon AI")

clock = pygame.time.Clock()
glow_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

angle = 0
orbit_radius = 150

gas_particles = []
for i in range(150):
    gas_particles.append({
        "angle": random.uniform(0, 6.28),
        "radius": random.randint(75, 115),
        "speed": random.uniform(0.03, 0.06),
        "colour": random.choice([
            (255, 100, 0),
            (255, 220, 0),
            (255, 40, 0)
        ])
    })



particles = []
for i in range(100):
    particles.append({
        "angle": random.uniform(0, 2 * math.pi),
        "radius": random.randint(100, 220),
        "speed": 0.02,
        "colour": random.choice([
            (255, 40, 0),  #Firery red-orange
            (255, 100, 0), #Deep orange
            (255, 180, 0),  #Golden orange
            (255, 255, 100),  #Bright yellow
            (255, 245, 220)   # Hot white
        ])
    })
running = True 

while running:
    screen.fill((5,5,15))
    glow_surface.fill((0, 0, 0, 0))

    for i in range(30):
        radius = 160 - i * 2
        alpha = 2 + i
        pygame.draw.circle(glow_surface, (255, 80, 0, alpha), 
                           (WIDTH//2, HEIGHT//2), radius) 

    screen.blit(glow_surface, (0, 0))
    pygame.draw.circle(screen, (100,30,0), (WIDTH//2,HEIGHT//2), 105)
    pygame.draw.circle(screen, (255,120,0), (WIDTH//2, HEIGHT//2), 85)
    pygame.draw.circle(screen, (0,0,0), (WIDTH//2, HEIGHT//2), 65)
    pygame.draw.circle(screen, (255,200,50),(WIDTH//2,HEIGHT//2),95,3)
    pygame.draw.circle(screen, (255, 80, 0), (WIDTH//2, HEIGHT//2), 110, 2)
    for particle in particles:
        particle_x = WIDTH//2 + particle["radius"] * math.cos(particle["angle"])
        particle_y = HEIGHT//2 + particle["radius"] * math.sin(particle["angle"])
        pygame.draw.circle(screen, particle["colour"], (int(particle_x), int(particle_y)), 2)
        particle["angle"] += particle["speed"]
        if particle["radius"] <= 120:
            particle["radius"] -= 0.20
        else:
            particle["radius"] -= 0.05
        particle["speed"] += 0.00001
        if particle["radius"] <= 65:
            particle["radius"] = random.randint(90, 260)
            particle["speed"] = 0.02

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for gas_particle in gas_particles:
        gas_particle["angle"] += gas_particle["speed"]
        gas_particle["radius"] += random.uniform(-0.2, 0.2)
        gas_x = WIDTH/2 + gas_particle["radius"] * math.cos(gas_particle["angle"])
        gas_y = HEIGHT/2 + gas_particle["radius"] * math.sin (gas_particle["angle"])
        pygame.draw.circle(screen, gas_particle["colour"], (int(gas_x), int(gas_y)), 2)

    pygame.display.flip()
    clock.tick(60)
        

pygame.quit()