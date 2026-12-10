import pygame
#from Outils import SpriteSheet


class Joueur:

    ### ---constructeur--- ###
    def __init__(self, position_x:int, position_y:int):
        """
        constructeur de la classe joueur qui prend en entree les coordonnees (position_x,position_y) et image

        on envisage peut etre enlever image des parametres
        """
        self.position_x = position_x #position horizontale
        self.position_y = position_y #position verticale
        
        self.image1 = pygame.image.load("../images/PERSO-37.png")
        self.image1 = pygame.transform.scale(self.image1, (64, 96))
        self.image2 = pygame.image.load("../images/PERSO-38.png")
        self.image2 = pygame.transform.scale(self.image2, (64, 96))
        self.image = self.image1
        
        self.vitesse = 200# pixels par seconde
        self.velocity_x = 0
        self.velocity_y = 0
        self.rect = self.image.get_rect()
        self.rect.x = self.position_x
        self.rect.y = self.position_y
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
    
    def update(self, dt:float,tiles):
        self.horizontal_movement(dt)
        self.checkCollisionsx(tiles)
        self.vertical_movement(dt)
        self.checkCollisionsy(tiles)
        
        
        
    def horizontal_movement(self, dt:float):  
        """
        methode qui permet de deplacer le personnage sur l'axe des abscisses de la map

        entree: dt -> temps que dur un frame et donc a un impact sur la vitesse du perso
        """
        
        touches = pygame.key.get_pressed()
        self.velocity_x = 0
        if touches[pygame.K_LEFT]:
            self.velocity_x -= self.vitesse*dt #va vers la gauche
            self.set_image(self.image2)
        if touches[pygame.K_RIGHT]:
            self.velocity_x += self.vitesse*dt #va vers la droite
            self.set_image(self.image1)
        self.position_x += self.velocity_x
        self.rect.x = round(self.position_x)
        

        
    def vertical_movement(self,dt:float):    
        touches = pygame.key.get_pressed()
        self.velocity_y = 0
        if touches[pygame.K_UP]:
            self.velocity_y -= self.vitesse*dt #va vers le haut
        if touches[pygame.K_DOWN]:
            self.velocity_y += self.vitesse*dt #va vers le bas
        self.position_y += self.velocity_y
        self.rect.y = round(self.position_y)


    def dessiner(self, surface):
        """
            methode qui permet de dessiner l image sur une surface
        """
        surface.blit(self.image, (self.position_x, self.position_y))

    
    def get_hits(self,tiles):
        hits = []
        for tile in tiles:
            if self.rect.colliderect(tile):
                hits.append(tile)
        return hits
    
    def checkCollisionsx(self,tiles):
        collisions = self.get_hits(tiles)
        for tile in collisions:
            if self.velocity_x> 0 :
                self.position_x = tile.rect.left - tile.rect.w
                self.rect.x = self.position_x
            elif self.velocity_x < 0 :
                self.position_x = tile.rect.right
                self.rect.x = self.position_x
                
                
                
    def checkCollisionsy(self,tiles):
        collisions = self.get_hits(tiles)
        for tile in collisions:
            if self.velocity_y> 0 :
                self.position_y = tile.rect.top - self.rect.h
                self.rect.y = self.position_y
            elif self.velocity_y < 0 :
                self.position_y = tile.rect.bottom 
                self.rect.y= self.position_y
            