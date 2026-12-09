import pygame, csv, os
from Outils import SpriteSheet

class Tuile:
    """
    Classe pour creer une tuile avec une image, une position et un rectangle.
    """
    def __init__(self, spritesheet, image_x, image_y, position_x, position_y, taille=32):
        """
        Constructeur pour initialiser l'image, la position et son rectangle
        a partir d'un spritesheet et le nom de l'image.
        
        Parametres:
        spritesheet: un objet spritesheet
        nom_image: le nom de l'image
        position_x (int): la position x de la tuile
        position_y (int): la position y de la tuile
        """
        
        #self.image = spritesheet.parse(nom_image)
        self.image = spritesheet.get_image(image_x*taille, image_y*taille)
        self.image = pygame.transform.scale(self.image, (64, 64))
        self.rect = self.image.get_rect()
        self.rect.x, self.rect.y = position_x, position_y
        
    #-----Getters-----
    def get_rect(self):
        return self.rect
    
    
    def dessiner(self, surface):
        """
        Methode pour dessiner l'image de la tuile sur une surface.
        """
        surface.blit(self.image, (self.rect.x, self.rect.y))
    
    

class Niveau:
    """
    Classe pour charger et afficher un niveau a partir d'un fichier json et son spritesheet.
    """
    def __init__(self, nom_csv, nom_spritesheet, debut_x, debut_y):
        """
        Constructeur pour initialiser le fichier json, le spritesheet et la position d'ou le
        joueur commencera.
        
        Parametres:
        nom_csv: le nom du fichier csv
        nom_spritesheet: le nom du fichier du spritesheet
        debut_x (int): la position x du debut du niveau pour le joueur
        debut_y (int): la position y du debut du niveau pour le joueur
        """
        
        self.fichier = os.path.join("..", "niveau", nom_csv)
        self.spritesheet = SpriteSheet(nom_spritesheet)
        self.debut_x, self.debut_y = debut_x, debut_y
        
        self.niveau = self.charger_tuiles(self.fichier)
        self.surface_niveau = pygame.Surface((self.largeur_niveau, self.hauteur_niveau), pygame.SRCALPHA)
        self.charger_niveau()
        
    def get_niveau(self):
        return self.niveau
    
    
    def dessiner(self, surface):
        """
        Methode pour dessiner tout le niveau d'un coup.
        """
        surface.blit(self.surface_niveau, (0, 0))
        
    
    def lire_csv(self, fichier_csv):
        """
        Methode pour lire le csv et mettre ces donnees dans une liste, creant
        une matrice.
        
        Parametres:
        fichier_csv: le fichier csv qui sera lu et charger
        """
        
        carte = []
        with open(fichier_csv) as donnees:
            donnees = csv.reader(donnees, delimiter = ',')
            for ligne in donnees:
                carte.append(ligne)
        return carte
        
    
    def charger_tuiles(self, fichier_csv):
        """
        Methode pour charger l'image et la position de toutes les tuiles qui constitue
        le niveau, a partir d'un fichier csv transformer en matrice grace a la methode
        self.lire_csv().
        
        Parametres:
        fichier_csv: le fichier csv qui sera transformer en matrcie 
        """
        
        carte = self.lire_csv(fichier_csv)
        niveau = []
        x, y = 0, 0
        for ligne in carte:
            x = 0
            for tuile in ligne:
                if tuile == '0':
                    niveau.append(Tuile(self.spritesheet, 0, 0, x*64, y*64))#x*128, y*128))
                elif tuile == '1':
                    niveau.append(Tuile(self.spritesheet, 1, 0, x*64, y*64))
                elif tuile == '2':
                    niveau.append(Tuile(self.spritesheet, 2, 0, x*64, y*64))
                elif tuile == '3':
                    niveau.append(Tuile(self.spritesheet, 3, 0, x*64, y*64))
                elif tuile == '4':
                    niveau.append(Tuile(self.spritesheet, 0, 1, x*64, y*64))
                elif tuile == '5':
                    niveau.append(Tuile(self.spritesheet, 1, 1, x*64, y*64))
                
                x += 1
            
            y+= 1
            
        self.largeur_niveau, self.hauteur_niveau = 128 * x, 128 * y
        return niveau
    
    
    def charger_niveau(self):
        """
        Methode pour dessiner toutes les tuiles sur une surface.
        """
        for tuile in self.niveau:
            tuile.dessiner(self.surface_niveau)