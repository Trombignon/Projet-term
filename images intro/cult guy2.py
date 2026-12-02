import warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)

import pygame
import time
import random
from random import randint
from typing import List
from pygame.locals import *
cult_guy1 = False
cultguy_timer = 0
cultguy_delay = 250
texte1_affiche = False
texte2_affiche = False

texte1 = "we are heaven's gate."
texte2 = "welcome"


# Initialisation de pygame
pygame.init()

# Initialiser le module mixer
pygame.mixer.init()

# creer des canaux
channel1 = pygame.mixer.Channel(0)
channel2 = pygame.mixer.Channel(1)


# Create the clock ONCE at the beginning
horloge = pygame.time.Clock()

# Paramètres de la fenêtre
LARGEUR= 1500
HAUTEUR = 1000
fenetre = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("intro thing")

# Changer l'icône de la fenêtre
icone = pygame.image.load("icone.png")  
pygame.display.set_icon(icone)

# Police de texte
font = pygame.font.Font("game_over.ttf", 100)

DARKRED = (115, 8, 0)
NOIR = (0, 0, 0)
BLANC = (255, 255, 255)
GRIS = (200, 200, 200)
RED = (255, 0, 0)
ROUGE = (255, 0, 0)
JAUNE = (255, 251, 0)
JAUNE_FONCE = (219, 172, 6)

image_cult_guy1 = pygame.image.load("cult_guy1.png")
image_cult_guy1 = pygame.transform.scale(image_cult_guy1, (728, 560))
image_cult_guy2 = pygame.image.load("cult_guy2.png")
image_cult_guy2 = pygame.transform.scale(image_cult_guy2, (728, 560))
image_text_bubble = pygame.image.load("text_bubble.png")
image_text_bubble = pygame.transform.scale(image_text_bubble, (790, 560))
church = pygame.image.load("church.png")
church = pygame.transform.scale(church, (LARGEUR, HAUTEUR))
church_inside = pygame.image.load("church_inside.png")
church_inside = pygame.transform.scale(church_inside, (LARGEUR, HAUTEUR))

# Variables de jeu
input_active = False
scene = "debut"

fin = False

def jeu():
    global scene
    fin = False




def afficher_texte(texte, x, y, couleur):
    """
    Cette fonction permet d'afficher du texte dans une fenêtre Pygame à partir d'une position donnée (x, y). Si une ligne de texte dépasse
    la largeur de la fenêtre, elle est automatiquement coupée et continuée à la ligne suivante.

    Paramètres :
    -----------
        texte(str) : Le texte à afficher.
        
        x(int) : La position en pixels sur l'axe des abscisses (horizontal) où le texte commence à être affiché.
        
        y(int) : La position en pixels sur l'axe des ordonnées (vertical) où le texte commence à être affiché.
        
        couleur(tuple): Une couleur définie sous forme de tuple (R, G, B) pour la couleur du texte.
    """
    mots = texte.split(' ')
    ligne_actuelle = ''
    y_offset = 0  

    for mot in mots:
        # Vérifie si on peut ajouter le mot à la ligne actuelle
        if font.size(ligne_actuelle + mot)[0] <= LARGEUR - x:
            ligne_actuelle += mot + ' '
        else:
            # Dessine la ligne actuelle et réinitialise pour la nouvelle ligne
            fenetre.blit(font.render(ligne_actuelle.strip(), True, couleur), (x, y + y_offset))
            ligne_actuelle = mot + ' '
            y_offset += font.get_height()  # Augmente l'offset pour la prochaine ligne

    # Dessine la dernière ligne si elle n'est pas vide
    if ligne_actuelle:
        fenetre.blit(font.render(ligne_actuelle.strip(), True, couleur), (x, y + y_offset))
        


        
def input_text(x, y, largeur, hauteur, couleur_fond, couleur_texte):
    """
    Cette fonction gère la saisie de texte par l'utilisateur dans une zone de texte définie dans une fenêtre Pygame.
    L'utilisateur peut entrer du texte jusqu'à appuyer sur la touche "Entrée", moment auquel la saisie est terminée
    et le texte saisi est retourné.

    Paramètres :
    -----------
        x (int) : La position en pixels sur l'axe des abscisses (horizontal) où la zone de texte commence à être affichée.

        y (int) : La position en pixels sur l'axe des ordonnées (vertical) où la zone de texte commence à être affichée.

        largeur (int) : La largeur de la zone de texte en pixels.

        hauteur (int) : La hauteur de la zone de texte en pixels.

        couleur_fond (tuple) : La couleur de fond de la zone de texte, définie sous forme de tuple (R, G, B).

        couleur_texte (tuple) : La couleur du texte dans la zone de texte, définie sous forme de tuple (R, G, B).

    Returns :
    -------
        texte (str) : Le texte saisi par l'utilisateur.
    """
    global input_active
    input_active = True
    texte = ""

    while input_active:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    input_active = False  # Désactive l'input
                    return texte  # Retourne le texte saisi
                elif event.key == pygame.K_BACKSPACE:
                    texte = texte[:-1]  # Supprime le dernier caractère
                else:
                    texte += event.unicode  # Ajoute le caractère à la chaîne

        # Afficher la zone de texte
        pygame.draw.rect(fenetre, couleur_fond, (x, y, largeur, hauteur))

        # Afficher le texte
        texte_surface = font.render(texte, True, couleur_texte)
        fenetre.blit(texte_surface, (x + 10, y + 10))

        pygame.display.flip()  # Met à jour l'affichage
        
def dessiner_bouton(texte, x, y, largeur, hauteur, couleur1, couleur2, couleurtexte, action=None, visible=True):
    """
    Cette fonction dessine un bouton interactif dans une fenêtre Pygame. Le bouton change de couleur lorsque la souris le survole,
    et exécute une action si l'utilisateur clique dessus.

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

        action (fonction, optionnel) : Une fonction à exécuter lorsque le bouton est cliqué. Par défaut, aucune action n'est exécutée.
    
        visible (bool) : Bouton transparent ou pas
    """
    
    # Calculer la taille du texte
    largeur_texte, hauteur_texte = font.size(texte)
    largeur_bouton = max(largeur, largeur_texte + 20)  # Ajouter un peu de marge
    hauteur_bouton = max(hauteur, hauteur_texte + 10)  # Ajouter un peu de marge

    souris = pygame.mouse.get_pos()
    clic = pygame.mouse.get_pressed()

    # Détection de survol de la souris
    if x + largeur_bouton > souris[0] > x and y + hauteur_bouton > souris[1] > y:
        if visible:
            pygame.draw.rect(fenetre, couleur2, (x, y, largeur_bouton, hauteur_bouton))
        if clic[0] == 1 and action is not None:
            time.sleep(0.2)
            action()
            
    else:
        if visible:
            pygame.draw.rect(fenetre, couleur1, (x, y, largeur_bouton, hauteur_bouton))
            
    if visible:
        # Dessiner le texte centré dans le bouton
        texte_surface = font.render(texte, True, couleurtexte)
        texte_rect = texte_surface.get_rect(center=(x + largeur_bouton // 2, y + hauteur_bouton // 2))
        fenetre.blit(texte_surface, texte_rect)
    
def anim_cult_guy(x, y, dt):
    
    """
        cette fonction permet au personnage d'ouvrir et fermer la bouche
        
        paramètres:
            x(int): coordonnées du personnage
            y(int): coordonnées du personnage
            dt(float): temps ecoule depuis la meme mise a jour
            
        pre-conditions:
            x et y doivent etre dans le cardre de largeur et hauteur de la fenetre

    """
    global cult_guy1, cultguy_timer
    
    cultguy_timer += dt
    if cultguy_timer >= cultguy_delay:
        cultguy_timer = 0
        cult_guy1 = not cult_guy1
    
    if cult_guy1:
        fenetre.blit(image_cult_guy1, (x, y))
    else:
        fenetre.blit(image_cult_guy2, (x, y))
        
    pygame.display.update()
    


def display_text_animation(string, x, y, previous_text="", previous_x=0, previous_y=0):
    text = ""

    for lettre in string:
        text += lettre

        # Redraw the bubble
        fenetre.blit(image_text_bubble, (500, 50))

        # Keep the previous text visible
        if previous_text:
            previous_surface = font.render(previous_text, True, NOIR)
            previous_rect = previous_surface.get_rect(
                center=(previous_x, previous_y)
            )
            fenetre.blit(previous_surface, previous_rect)

        # Draw the current animated text
        text_surface = font.render(text, True, NOIR)
        text_rect = text_surface.get_rect(center=(x, y))
        fenetre.blit(text_surface, text_rect)

        pygame.display.flip()

        # Check events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        pygame.time.wait(100)

def choix_gauche():
    global scene, texte1_affiche, texte2_affiche

    if scene == "debut":
        scene = "intro"
        texte1_affiche = False
        texte2_affiche = False
    
        

   


scene_precedente = None

# Boucle principale du jeu, tant que le jeu n'est pas fini on continue
while fin == False:
    dt = horloge.tick(60)  # milliseconds since last frame

    # Boucle de gestion des évènements dans la fenêtre 
    for event in pygame.event.get():

        # Si l'utilisateur appuie sur la croix en haut à droite, cela met fin au jeu et ferme pygame 
        if event.type == pygame.QUIT:
            fin = True
            
    if scene != scene_precedente:
        pygame.mixer.stop()   # stop all currently playing sounds
        scene_precedente = scene 
     
    if scene == "debut":
            fenetre.blit(church, (0, 0))
            dessiner_bouton("start", 150, 800, 200, 50, BLANC, BLANC, NOIR, choix_gauche)
            
            
        
#scenes pizza        
        

    elif scene == "intro":
        fenetre.blit(church_inside, (0, 0))
        fenetre.blit(image_text_bubble, (500, 50))

        anim_cult_guy(500, 350, dt)

        if not texte1_affiche:
            display_text_animation(
                texte1, 800, 200
            )
            texte1_affiche = True

        if not texte2_affiche:
            display_text_animation(
                texte2, 700, 250,
                texte1, 800, 200
            )
            texte2_affiche = True

        # Keep both texts visible after the animations
        if texte1_affiche and texte2_affiche:

            text1_surface = font.render(texte1, True, NOIR)
            text1_rect = text1_surface.get_rect(center=(800, 200))
            fenetre.blit(text1_surface, text1_rect)

            text2_surface = font.render(texte2, True, NOIR)
            text2_rect = text2_surface.get_rect(center=(700, 250))
            fenetre.blit(text2_surface, text2_rect)
            
            
    # Mise à jour de l'affichage
    pygame.display.flip()

    horloge.tick(60)  

# Lance le jeu
jeu()
# On attend 3 secondes
time.sleep(2)
# La fenêtre de jeu se ferme
pygame.quit()
        
            
    

        
