import pygame
from Outils import display_text_animation


class Cultist:
    """
    classe qui définit le cultiste dans l'intro
    """
    def __init__(self, position_x, position_y):
        """
        Constructeur pour initialiser l'image, la position, l'animation du cultiste et le texte
        
        Parametres:
        position_x (int): la position x de l'image
        position_y (int): la position y de l'image
        """
        self.position_x = position_x #position horizontale
        self.position_y = position_y #position verticale
        self.image_cult_guy1 = pygame.image.load("../images/cult_guy1.png")
        self.image_cult_guy1 = pygame.transform.scale(self.image_cult_guy1, (728, 560))
        self.image_cult_guy2 = pygame.image.load("../images/cult_guy2.png")
        self.image_cult_guy2 = pygame.transform.scale(self.image_cult_guy2, (728, 560))
        
        assert type(position_x) == int
        assert type(position_y) == int
        
        self.cult_guy1 = False
        self.cultguy_timer = 0
        self.cultguy_delay = 0.5
        
        self.texte1 = "we are heaven's gate."
        self.texte2 = "welcome..."
        self.texte1_affiche = False
        self.texte2_affiche = False
        
    ### ---getters--- ###
    def get_position_x(self):
        """
        getter pour la position x
        """
        return self.position_x

    def get_position_y(self):
        """
        getter pour la position y
        """
        return self.position_y

    def get_image_cult_guy1(self):
        """
        getter pour l'image 1
        """
        return self.image_cult_guy1
    
    def get_image_cult_guy2(self):
        """
        getter pour l'image 2
        """
        return self.image_cult_guy2


    ### ---setters--- ###
    def set_position_x(self, nv_position_x):
        """
        setter pour changer la position x
        """
        self.position_x = nv_position_x

    def set_position_y(self, nv_position_y):
        """
        setter pour changer la position y
        """
        self.position_y = nv_position_y

    def set_image_cult_guy1(self, nv_image_cult_guy1):
        """
        setter pour changer l'image 1
        """
        self.image_cult_guy1 = nv_image_cult_guy1
        
    def set_image_cult_guy2(self, nv_image_cult_guy2):
        """
        setter pour changer l'image 2
        """
        self.image_cult_guy2 = nv_image_cult_guy2
        
    def update(self, dt):
        self.image = self.anim_cult_guy(dt)
        
    def dessiner(self, surface):
        """
            methode qui permet de dessiner l image sur une surface
        """
        surface.blit(self.image, (self.position_x, self.position_y))
        
    def anim_cult_guy(self, dt):
        """
        Cette fonction permet au personnage de bouger les yeux.

        Paramètres:
            self: permet d'accéder aux attributs du personnage
            dt (float): temps écoulé depuis la dernière mise à jour
        """

        self.cultguy_timer += dt

        if self.cultguy_timer >= self.cultguy_delay:
            self.cultguy_timer = 0
            self.cult_guy1 = not self.cult_guy1

        if self.cult_guy1:
            return self.image_cult_guy1
        else:
            return self.image_cult_guy2
        
    
    def texte(self, surface):
        """
        permet d'afficher le texte caractère par caractère avec une animation
        """
        font = pygame.font.Font("../fonts/upheaval/upheavtt.ttf", 33)
        
        if not self.texte1_affiche:
            display_text_animation(self.texte1, 670, 350, surface)
            self.texte1_affiche = True

        if not self.texte2_affiche:
            display_text_animation(self.texte2, 670, 380, surface, self.texte1, 670, 350)
            self.texte2_affiche = True

        # Keep both texts visible after the animations
        if self.texte1_affiche and self.texte2_affiche:

            self.text1_surface = font.render(self.texte1, True, "black")
            self.text1_rect = self.text1_surface.get_rect(center=(670, 350))
            surface.blit(self.text1_surface, self.text1_rect)

            self.text2_surface = font.render(self.texte2, True, "black")
            self.text2_rect = self.text2_surface.get_rect(center=(670, 380))
            surface.blit(self.text2_surface, self.text2_rect)
