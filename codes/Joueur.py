import pygame
#from Outils import SpriteSheet


class Joueur:

    ### ---constructeur--- ###
    def __init__(self, position_x:int, position_y:int, image):
        """
        constructeur de la classe joueur qui prend en entree les coordonnees (position_x,position_y) et image

        on envisage peut etre enlever image des parametres
        """
        self.position_x = position_x #position horizontale
        self.position_y = position_y #position verticale
        self.image = image
        self.vitesse = 200# pixels par seconde
        assert type(position_x) == int
        assert type(position_y) == int

    ### ---getters--- ###
    def get_position_x(self):
        return self.position_x

    def get_position_y(self):
        return self.position_y

    def get_image(self):
        return self.image


    ### ---setters--- ###
    def set_position_x(self, nv_position_x):
        self.position_x = nv_position_x

    def set_position_y(self, nv_position_y):
        self.position_y = nv_position_y

    def set_image(self, nv_image):
        self.image = nv_image

    
    ### ---methodes--- ###
    
    def update(self, dt:float):
        """
        methode qui permet de deplacer le personnage sur la map

        entree: dt -> temps que dur un frame et donc a un impact sur la vitesse du perso
        """
        touches = pygame.key.get_pressed()
        if touches[pygame.K_LEFT]:
            self.position_x -= self.vitesse*dt #va vers la gauche
        if touches[pygame.K_RIGHT]:
            self.position_x += self.vitesse*dt #va vers la droite
        if touches[pygame.K_UP]:
            self.position_y -= self.vitesse*dt #va vers le haut
        if touches[pygame.K_DOWN]:
            self.position_y += self.vitesse*dt #va vers le bas


    def dessiner(self, surface):
        """
            methode qui permet de dessiner l image sur une surface
        """
        surface.blit(self.image, (self.position_x, self.position_y))

    def colision(self):
        pass
