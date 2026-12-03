import pygame
from Joueur import Joueur
from Niveau import Niveau
from Outils import SpriteSheet, dessiner_bouton, afficher_texte


class SceneJeu:
    """
    Classe pour la scene de jeu.
    """
    def __init__(self, jeu):
        """
        Constructeur qui initialise les variable pour la scene.
        
        Parametre:
        Prends en parametre l'objet Jeu()
        """
        #assert isinstance(jeu, Jeu), "La variable mit en parametre n'est pas l'objet Jeu()"
        self.jeu = jeu
        self.image1 = pygame.image.load("../images/PERSO-37.png")
        self.image1 = pygame.transform.scale(self.image1, (128, 48*4))
        self.perso1 = Joueur(50, 50, self.image1)
        
    
    def handle_events(self, event):
        """
        Méthode qui gère tout les evenements qui se passe dans la classe SceneJeu.
        
        Paramètre:
        event: prends un event en paramètre passer par la classe Jeu.
        """
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_ESCAPE:
                self.jeu.set_scene(MenuPrincipale(self.jeu))
                
    
    def update(self, dt):
        """
        Méthode pour mettre a jour l'etat de la classe SceneJeu.
        """
        self.perso1.update(dt)
    
    
    def dessiner(self, surface):
        """
        Méthode qui gere l'affichage de la classe.
        
        Paramètre:
        surface: prends une surface en paramètre tel que ecran
        """
        surface.fill("white")
        self.perso1.dessiner(surface)
        
    

class MenuPrincipale:
    
    def __init__(self, jeu):
        
        self.jeu = jeu
        self.eglise = pygame.image.load("../images/church.png")
        
    
    def handle_events(self, event):
        
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_ESCAPE:
                self.jeu.set_running(False)
            
    
    def update(self, dt):
        
        pass
        
    
    def dessiner(self, surface):
        
        surface.fill("white")
        afficher_texte("HEAVEN'S GATE", self.jeu.get_largeur_ecran()//2 - 700, 50, "black", surface)
        if dessiner_bouton("Commencer", self.jeu.get_largeur_ecran()//2 - 200, 450, 400, 100, "black", (75,75,75), "white", surface):
            self.jeu.set_scene(SceneJeu(self.jeu))
        
        if dessiner_bouton("Quitter", self.jeu.get_largeur_ecran()//2 - 200, 650, 400, 100, "black", (75,75,75), "white", surface):
            self.jeu.set_running(False)
        
    

class intro:
    
    def __init__(self, jeu):
        self.jeu = jeu
        
        self.cultiste1 = pygame.image.load("../images/cult_guy1.png")
        self.cultiste1 = pygame.transform.scale(image_cult_guy1, (728, 560))
        self.cultiste2 = pygame.image.load("../images/cult_guy.png")
        self.cultiste2 = pygame.transform.scale(image_cult_guy2, (728, 560))
        cult_guy1 = False
        cultguy_timer = 0
        cultguy_delay = 250
        texte1_affiche = False
        texte2_affiche = False

        texte1 = "we are heaven's gate."
        texte2 = "welcome"
        
        
    def handle_events(self, event):
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_ESCAPE:
                self.jeu.set_scene(MenuPrincipale(self.jeu))
                
    
    def update(self, dt):
        pass
    
    
    def dessiner(self, surface):
        surface.fill("white")