import pygame, json, os, time

class SpriteSheet:
    """
    Classe pour gérer les spritesheets.
    """
    def __init__(self, nom_fichier):
        """
        Constructeur qui charge l'image mit en paramètre ainsi que le fichier json
        de cette image.
        """
        assert isinstance(nom_fichier, str), "Le fichier mit en parametre n'est pas une chaine de caractere"
        
        self.nom_fichier = os.path.join("..", "images", "spritesheets", nom_fichier)
        self.spritesheet =  pygame.image.load(self.nom_fichier).convert_alpha()
        self.meta_data = self.nom_fichier.replace(".png", ".json")
        #with open(self.meta_data) as fichier:    # pas utile pour l'instant
            #self.donnees = json.load(fichier)
        
    
    def get_image(self, position_x, position_y, width=32, height=32, scale=1):
        """
        Méthode pour charger une certaine image dans le spritesheet à partir
        de sa position et sa taille, et la tansforme à l'echelle requis.
        """
        assert isinstance(position_x, int), "Le premier argument n'est pas un entier"
        assert isinstance(position_y, int), "Le second argument n'est pas un entier"
        assert isinstance(width, int), "Le troisieme argument n'est pas un entier"
        assert isinstance(height, int), "Le quatrieme argument n'est pas un entier"
        assert isinstance(scale, int) or isinstance(scale, float), "Le dernier argument n'est pas un entier ni un float"
        
        image = pygame.Surface((width, height), pygame.SRCALPHA)
        image.blit(self.spritesheet, (0,0), (position_x, position_y, width, height))
        image = pygame.transform.scale(image, (width * scale, height * scale))
        return image
    
    
    #-----methode inutile sans fichier json-----
    def parse(self, nom_image):
        pass
    
    #-----methode inutile sans fichier json-----
    def assigner_cle(self, nb_colones, nb_lignes, taille=32):
        dico = {}
        for y in range(nb_lignes):
            for i in range(nb_colones):
                dico[str(i)] = self.get_image(i*taille, y*taille)
    

def dessiner_bouton(texte, x, y, largeur, hauteur, couleur1, couleur2, couleurtexte, fenetre, action=None, visible=True):
    """
    Cette fonction dessine un bouton interactif dans une fenêtre Pygame. Le bouton change de couleur lorsque la souris le survole,
    et exécute une action ou renvoie True si l'utilisateur clique dessus.

    Paramètres :
    -----------
        texte (str) : Le texte à afficher à l'intérieur du bouton.

        x (int) : La position en pixels sur l'axe des abscisses (horizontal) où le bouton commence à être dessiné.

        y (int) : La position en pixels sur l'axe des ordonnées (vertical) où le bouton commence à être dessiné.

        largeur (int) : La largeur souhaitée du bouton. La largeur réelle sera ajustée en fonction de la taille du texte.

        hauteur (int) : La hauteur souhaitée du bouton. La hauteur réelle sera ajustée en fonction de la taille du texte.

        couleur1 (tuple) : La couleur du bouton sous forme de tuple (R, G, B) lorsque la souris n'est pas dessus.

        couleur2 (tuple) : La couleur du bouton sous forme de tuple (R, G, B) lorsque la souris survole le bouton.

        couleurtexte (tuple) : La couleur du texte du bouton sous forme de tuple (R, G, B).
        
        fenetre: la surface sur laquelle le texte sera dessiner

        action (fonction, optionnel) : Une fonction à exécuter lorsque le bouton est cliqué. Par défaut, aucune action n'est exécutée.
    
        visible (bool) : Bouton transparent ou pas
    """
    
    # Calculer la taille du texte
    font = pygame.font.Font("../fonts/upheaval/upheavtt.ttf", 40)
    largeur_texte, hauteur_texte = font.size(texte)
    largeur_bouton = max(largeur, largeur_texte + 20)  # Ajouter un peu de marge
    hauteur_bouton = max(hauteur, hauteur_texte + 10)  # Ajouter un peu de marge

    souris = pygame.mouse.get_pos()
    clic = pygame.mouse.get_pressed()

    # Détection de survol de la souris
    if x + largeur_bouton > souris[0] > x and y + hauteur_bouton > souris[1] > y:
        if visible:
            pygame.draw.rect(fenetre, couleur2, (x, y, largeur_bouton, hauteur_bouton), 0, 20)
        if clic[0] == 1 and action is not None:
            time.sleep(0.2)
            action()
        
        elif clic[0] == 1 and action is None:
            return True # sera changer plus tard pour eviter de sortir du programme avant sa fin
            
    else:
        if visible:
            pygame.draw.rect(fenetre, couleur1, (x, y, largeur_bouton, hauteur_bouton), 0, 20)
            
    if visible:
        # Dessiner le texte centré dans le bouton
        texte_surface = font.render(texte, True, couleurtexte)
        texte_rect = texte_surface.get_rect(center=(x + largeur_bouton // 2, y + hauteur_bouton // 2))
        fenetre.blit(texte_surface, texte_rect)
        
    

def afficher_texte(texte, x, y, couleur, fenetre, taille = 33):
    """
    Cette fonction permet d'afficher du texte dans une fenêtre Pygame à partir d'une position donnée (x, y). Si une ligne de texte dépasse
    la largeur de la fenêtre, elle est automatiquement coupée et continuée à la ligne suivante.

    Paramètres :
    -----------
        texte(str) : Le texte à afficher.
        
        x(int) : La position en pixels sur l'axe des abscisses (horizontal) où le texte commence à être affiché.
        
        y(int) : La position en pixels sur l'axe des ordonnées (vertical) où le texte commence à être affiché.
        
        couleur(tuple): Une couleur définie sous forme de tuple (R, G, B) pour la couleur du texte.
        
        fenetre: la surface ou sera dessiner le texte
        
        taille (int): taille du texte
    """
    font = pygame.font.Font("../fonts/upheaval/upheavtt.ttf", taille)
    mots = texte.split(' ')
    ligne_actuelle = ''
    y_offset = 0  

    for mot in mots:
        # Vérifie si on peut ajouter le mot à la ligne actuelle
        if font.size(ligne_actuelle + mot)[0] <= 1920 - x:
            ligne_actuelle += mot + ' '
        else:
            # Dessine la ligne actuelle et réinitialise pour la nouvelle ligne
            fenetre.blit(font.render(ligne_actuelle.strip(), True, couleur), (x, y + y_offset))
            ligne_actuelle = mot + ' '
            y_offset += font.get_height()  # Augmente l'offset pour la prochaine ligne

    # Dessine la dernière ligne si elle n'est pas vide
    if ligne_actuelle:
        fenetre.blit(font.render(ligne_actuelle.strip(), True, couleur), (x, y + y_offset))
        
    

def display_text_animation(string, x, y, fenetre, previous_text="", previous_x=0, previous_y=0, taille=33):
    """
    Methode pour animer du texte a partir d'une chaine de caracteres.
    
    Parametres:
    string (str): chaines de caracteres
    x, y (int): position x et y du texte
    previous_texte (str): chaine de caracteres precedente
    previous_x, previous_y (int): position de la chaine de caracteres precedente
    taille (int): taille du texte
    """
    font = pygame.font.Font("../fonts/upheaval/upheavtt.ttf", taille)
    text = ""
    
    for lettre in string:
        text += lettre

        # Redraw the bubble
        fenetre.blit(pygame.image.load("../images/text_bubble.png"), (400, 200))

        # Keep the previous text visible
        if previous_text:
            previous_surface = font.render(previous_text, True, "black")
            previous_rect = previous_surface.get_rect(center=(previous_x, previous_y))
            fenetre.blit(previous_surface, previous_rect)

        # Draw the current animated text
        text_surface = font.render(text, True, "black")
        text_rect = text_surface.get_rect(center=(x, y))
        fenetre.blit(text_surface, text_rect)
        
        pygame.display.flip()

        # Check events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        pygame.time.wait(100)