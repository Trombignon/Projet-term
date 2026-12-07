import pygame



class Cultist:
    def __init__(self, position_x, position_y, image_cult_guy1, image_cult_guy2):
        self.position_x = position_x #position horizontale
        self.position_y = position_y #position verticale
        self.image_cult_guy1 = image_cult_guy1
        self.image_cult_guy2 = image_cult_guy2
        assert type(position_x) == int
        assert type(position_y) == int
        self.cult_guy1 = False
        self.cultguy_timer = 0
        self.cultguy_delay = 250
        
    ### ---getters--- ###
    def get_position_x(self):
        return self.position_x

    def get_position_y(self):
        return self.position_y

    def get_image_cult_guy1(self):
        return self.image_cult_guy1
    
    def get_image_cult_guy2(self):
        return self.image_cult_guy2


    ### ---setters--- ###
    def set_position_x(self, nv_position_x):
        self.position_x = nv_position_x

    def set_position_y(self, nv_position_y):
        self.position_y = nv_position_y

    def set_image_cult_guy1(self, nv_image_cult_guy1):
        self.image_cult_guy1 = nv_image_cult_guy1
        
    def set_image_cult_guy2(self, nv_image_cult_guy2):
        self.image_cult_guy2 = nv_image_cult_guy2
        
    def dessiner(self, surface, dt):
        """
            methode qui permet de dessiner l image sur une surface
        """
        image = self.anim_cult_guy(dt)
        surface.blit(image, (self.position_x, self.position_y))
        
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

