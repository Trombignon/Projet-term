import pygame
from Scenes import MenuPrincipale

pygame.init()



class Jeu:
    """
    Classe qui gère la boucle principale du jeu.
    """
    def __init__(self):
        """
        Constructeur qui initialise la variable pour faire tourner la boucle principale,
        la surface sur laquelle tout est dessiner et la premiere scene.
        
        Paramètres:
        Ne prends aucun paramètres.
        """
        self.running = True
        
        self.taille_ecran = pygame.display.get_desktop_sizes()[0]
        self.ecran = pygame.display.set_mode(self.taille_ecran)
        
        self.icone = pygame.image.load("../images/cult_guy1.png")
        pygame.display.set_icon(self.icone)
        pygame.display.set_caption("Heaven's Gate")
        
        self.clock = pygame.time.Clock()
        
        icone = pygame.image.load("../images/cult_guy1.png")
        pygame.display.set_icon(icone)
        pygame.display.set_caption("Heaven's Gate")
        
        self.scene = MenuPrincipale(self)
        
    
    def get_largeur_ecran(self):
        """
        Getter pour la largeur de l'ecran pygame.
        """
        return self.taille_ecran[0]
    
    
    def get_hauteur_ecran(self):
        """
        Getter pour la hauteur de l'ecran pygame.
        """
        return self.taille_ecran[1]
    
    
    def set_running(self, run):
        """
        Setter pour changer la valeur de self.running.
        
        Parmètre:
        run (bool): prends un boolèen en paramètre
        """
        assert isinstance(run, bool), "La variable mit en paramètre n'est un booléen"
        
        self.running = run
        
    
    def set_scene(self, new_scene):
        """
        Setter pour changer la scene a une nouvelle scene.
        
        Parmètre:
        Prends un object en paramètre
        """
        self.scene = new_scene
        
    
    def update(self, dt):
        """
        Méthode qui met à jour le status du jeu grace a dt.
        
        Paramètre:
        dt (float): une variable de type float
        """
        assert isinstance(dt, float), "dt n'est pas correct"
        
        self.scene.update(dt)
        
    
    def dessiner(self):
        """
        Méthode qui dessine le status
        """
        self.scene.dessiner(self.ecran)
        
    
    def lancer_boucle(self):
        """
        Méthode qui lance la boucle principale du jeu.
        """
        while self.running:

            dt = self.clock.tick(120) / 1000
            
            for event in pygame.event.get():
                
                if event.type == pygame.QUIT:
                    self.set_running(False)
                
                self.scene.handle_events(event)
            
            self.update(dt)
            self.dessiner()
            
            pygame.display.flip()
        
        pygame.quit()
        
    

jeu = Jeu()
jeu.lancer_boucle()