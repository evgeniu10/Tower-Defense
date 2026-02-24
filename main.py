import pygame

maxfps = 60
window_SIZE = (800, 600)

class Sprite:
    def __init__(self, center, image):
        self.image = image
        self.rect = image.get_frect()
        self.rect.center = center
        
    def render(self, surface):
        surface.blit(self.image, self.rect)

window = pygame.Window("Tower Defense", window_SIZE)
surface = window.get_surface()
clock = pygame.Clock()

player_image = pygame.Surface([50, 50])
player = Sprite([window_SIZE[0]/2, window_SIZE[1]/2], player_image)

running = True
while running:
    #обработка событий
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #обновление объектов

    #отрисовка
    surface.fill("red")
    player.render(surface)
    window.flip()

    clock.tick(maxfps)

