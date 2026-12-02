import pygame
#from Outils import SpriteSheet


class Joueur:

    def __init__(self, position_x, position_y, image, vitesse):
        self.position_x = position_x
        self.position_y = position_y
        self.image = image
        self.vitesse = vitesse  # pixels par seconde

    def get_position_x(self):
        return self.position_x

    def get_position_y(self):
        return self.position_y

    def get_image(self):
        return self.image

    def set_position_x(self, nv_position_x):
        self.position_x = nv_position_x

    def set_position_y(self, nv_position_y):
        self.position_y = nv_position_y

    def set_image(self, nv_image):
        self.image = nv_image

    def update(self, dt:float):
        """
        methode qui permet de deplacer le personnage sur la map

        entree: dt -> temps que dur un frame, pas encore utilise
        

        
        """
        touches = pygame.key.get_pressed()
        if touches[pygame.K_LEFT]:
            self.position_x -= self.vitesse
        if touches[pygame.K_RIGHT]:
            self.position_x += self.vitesse
        if touches[pygame.K_UP]:
            self.position_y -= self.vitesse
        if touches[pygame.K_DOWN]:
            self.position_y += self.vitesse


    def dessiner(self, surface):
        surface.blit(self.image, (self.position_x, self.position_y))
