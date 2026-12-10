import pygame
# from Outils import SpriteSheet


class Joueur:

    ### --- CONSTRUCTEUR --- ###
    def __init__(self, position_x: int, position_y: int):
        """
        Initialise un nouveau joueur.

        Cette méthode permet de créer le personnage, de définir sa position
        initiale, de charger ses images et d'initialiser ses paramètres
        de déplacement ainsi que son rectangle de collision.

        Entrées :
            position_x (int) : coordonnée horizontale initiale du joueur.
            position_y (int) : coordonnée verticale initiale du joueur.

        Sortie :
            Aucune. Initialise les attributs de l'objet.
        """

        self.position_x = position_x  # Position horizontale du joueur
        self.position_y = position_y  # Position verticale du joueur

        # Chargement et redimensionnement de la première image du personnage
        self.image1 = pygame.image.load("../images/PERSO-37.png")
        self.image1 = pygame.transform.scale(self.image1, (64, 96))

        # Chargement et redimensionnement de la deuxième image du personnage
        self.image2 = pygame.image.load("../images/PERSO-38.png")
        self.image2 = pygame.transform.scale(self.image2, (64, 96))

        self.image = self.image1  # Image affichée initialement

        self.vitesse = 200  # Vitesse de déplacement en pixels par seconde

        # Initialisation des déplacements horizontaux et verticaux
        self.velocity_x = 0
        self.velocity_y = 0

        # Création du rectangle de collision à partir des dimensions de l'image
        self.rect = self.image.get_rect()

        # Positionnement du rectangle de collision aux coordonnées du joueur
        self.rect.x = self.position_x
        self.rect.y = self.position_y

        # Vérification du type des coordonnées fournies
        assert type(position_x) == int
        assert type(position_y) == int


    ### --- GETTERS --- ###

    def get_position_x(self):
        """
        Récupère la position horizontale actuelle du joueur.

        Entrées :
            Aucune entrée supplémentaire (utilise self).

        Sortie :
            int ou float : coordonnée horizontale du joueur.
        """
        return self.position_x

    def get_position_y(self):
        """
        Récupère la position verticale actuelle du joueur.

        Entrées :
            Aucune entrée supplémentaire (utilise self).

        Sortie :
            int ou float : coordonnée verticale du joueur.
        """
        return self.position_y

    def get_image(self):
        """
        Récupère l'image actuellement utilisée pour représenter le joueur.

        Entrées :
            Aucune entrée supplémentaire (utilise self).

        Sortie :
            pygame.Surface : image actuelle du joueur.
        """
        return self.image


    ### --- SETTERS --- ###

    def set_position_x(self, nv_position_x):
        """
        Modifie la position horizontale du joueur.

        Entrées :
            nv_position_x : nouvelle coordonnée horizontale du joueur.

        Sortie :
            Aucune. Modifie directement l'attribut position_x.
        """
        self.position_x = nv_position_x

    def set_position_y(self, nv_position_y):
        """
        Modifie la position verticale du joueur.

        Entrées :
            nv_position_y : nouvelle coordonnée verticale du joueur.

        Sortie :
            Aucune. Modifie directement l'attribut position_y.
        """
        self.position_y = nv_position_y

    def set_image(self, nv_image):
        """
        Modifie l'image utilisée pour représenter le joueur.

        Entrées :
            nv_image (pygame.Surface) : nouvelle image du joueur.

        Sortie :
            Aucune. Modifie directement l'attribut image.
        """
        self.image = nv_image


    ### --- METHODES DE DEPLACEMENT ET DE GESTION --- ###

    def update(self, dt: float, tiles):
        """
        Actualise la position du joueur et gère ses collisions avec le décor.

        Cette méthode regroupe les différentes opérations nécessaires
        à la mise à jour du joueur à chaque frame du jeu.

        Les déplacements horizontaux et verticaux sont effectués séparément
        afin de pouvoir détecter et corriger les collisions sur chaque axe.

        Entrées :
            dt (float) : temps écoulé depuis la dernière frame, en secondes.
            tiles : liste des éléments du décor avec lesquels le joueur
                    peut entrer en collision.

        Sortie :
            Aucune. Met à jour la position du joueur.
        """

        self.horizontal_movement(dt)  # Déplacement sur l'axe horizontal
        self.checkCollisionsx(tiles)  # Vérification des collisions horizontales

        self.vertical_movement(dt)  # Déplacement sur l'axe vertical
        self.checkCollisionsy(tiles)  # Vérification des collisions verticales


    def horizontal_movement(self, dt: float):
        """
        Gère le déplacement horizontal du joueur à l'aide du clavier.

        La méthode détecte si l'utilisateur appuie sur la flèche gauche
        ou droite. Elle calcule ensuite le déplacement horizontal en
        fonction de la vitesse du joueur et du temps écoulé.

        L'image du personnage est également modifiée selon la direction
        du déplacement.

        Entrées :
            dt (float) : temps écoulé depuis la dernière frame, en secondes.

        Sortie :
            Aucune. Met à jour velocity_x, position_x, rect.x et image.
        """

        # Récupération de l'état des touches du clavier
        touches = pygame.key.get_pressed()

        # Réinitialisation du déplacement horizontal
        self.velocity_x = 0

        # Déplacement vers la gauche
        if touches[pygame.K_LEFT]:
            self.velocity_x -= self.vitesse * dt
            self.set_image(self.image2)  # Affichage de l'image orientée à gauche

        # Déplacement vers la droite
        if touches[pygame.K_RIGHT]:
            self.velocity_x += self.vitesse * dt
            self.set_image(self.image1)  # Affichage de l'image orientée à droite

        # Actualisation de la position horizontale
        self.position_x += self.velocity_x

        # Mise à jour du rectangle de collision (coordonnée entière)
        self.rect.x = round(self.position_x)


    def vertical_movement(self, dt: float):
        """
        Gère le déplacement vertical du joueur à l'aide du clavier.

        La méthode détecte si l'utilisateur appuie sur la flèche du haut
        ou du bas. Elle calcule ensuite le déplacement vertical en
        fonction de la vitesse du joueur et du temps écoulé.

        Entrées :
            dt (float) : temps écoulé depuis la dernière frame, en secondes.

        Sortie :
            Aucune. Met à jour velocity_y, position_y et rect.y.
        """

        # Récupération de l'état des touches du clavier
        touches = pygame.key.get_pressed()

        # Réinitialisation du déplacement vertical
        self.velocity_y = 0

        # Déplacement vers le haut
        if touches[pygame.K_UP]:
            self.velocity_y -= self.vitesse * dt

        # Déplacement vers le bas
        if touches[pygame.K_DOWN]:
            self.velocity_y += self.vitesse * dt

        # Actualisation de la position verticale
        self.position_y += self.velocity_y

        # Mise à jour du rectangle de collision
        self.rect.y = round(self.position_y)


    def dessiner(self, surface):
        """
        Affiche le joueur sur une surface Pygame.

        Cette méthode permet de dessiner l'image actuelle du personnage
        aux coordonnées définies par position_x et position_y.

        Entrées :
            surface (pygame.Surface) : surface Pygame sur laquelle
                                       le joueur doit être affiché.

        Sortie :
            Aucune. Dessine directement le joueur sur la surface fournie.
        """

        # Affichage de l'image du joueur sur la surface
        surface.blit(self.image, (self.position_x, self.position_y))


    ### --- METHODES DE GESTION DES COLLISIONS --- ###

    def get_hits(self, tiles):
        """
        Détecte les éléments du décor qui entrent en collision avec le joueur.

        La méthode parcourt l'ensemble des éléments de la liste tiles
        et vérifie si leur rectangle de collision intersecte celui du joueur.

        Les éléments en collision sont ajoutés à une liste qui sera
        retournée à la fin de la méthode.

        Entrées :
            tiles (list) : liste des éléments du décor à tester.
                          Chaque élément doit posséder un rectangle rect.

        Sortie :
            list : liste des éléments du décor en collision avec le joueur.
        """

        # Création d'une liste destinée à stocker les collisions détectées
        hits = []

        # Parcours de tous les éléments du décor
        for tile in tiles:

            # Vérification de l'intersection entre le joueur et l'élément
            if self.rect.colliderect(tile):
                hits.append(tile)  # Ajout de l'élément à la liste des collisions

        return hits  # Retourne la liste des éléments en collision


    def checkCollisionsx(self, tiles):
        """
        Gère les collisions du joueur sur l'axe horizontal.

        La méthode récupère les éléments du décor en collision avec le joueur
        et corrige sa position horizontale afin de l'empêcher de traverser
        les obstacles.

        Si le joueur se déplace vers la droite, il est replacé à gauche
        de l'obstacle.

        Si le joueur se déplace vers la gauche, il est replacé à droite
        de l'obstacle.

        Entrées :
            tiles (list) : liste des éléments du décor à tester.
                          Chaque élément possède un rectangle rect.

        Sortie :
            Aucune. Corrige position_x et rect.x en cas de collision.
        """

        # Récupération des éléments en collision avec le joueur
        collisions = self.get_hits(tiles)

        # Parcours des éléments détectés
        for tile in collisions:

            # Si le joueur se déplace vers la droite
            if self.velocity_x > 0:

                # Repositionnement du joueur contre le côté gauche de l'obstacle
                self.position_x = tile.rect.left - self.rect.w
                self.rect.x = self.position_x

            # Si le joueur se déplace vers la gauche
            elif self.velocity_x < 0:

                # Repositionnement du joueur contre le côté droit de l'obstacle
                self.position_x = tile.rect.right
                self.rect.x = self.position_x


    def checkCollisionsy(self, tiles):
        """
        Gère les collisions du joueur sur l'axe vertical.

        La méthode récupère les éléments du décor en collision avec le joueur
        et corrige sa position verticale afin de l'empêcher de traverser
        les obstacles.

        Si le joueur descend, il est replacé au-dessus de l'obstacle.

        Si le joueur monte, il est replacé en dessous de l'obstacle.

        Entrées :
            tiles (list) : liste des éléments du décor à tester.
                          Chaque élément possède un rectangle rect.

        Sortie :
            Aucune. Corrige position_y et rect.y en cas de collision.
        """

        # Récupération des éléments en collision avec le joueur
        collisions = self.get_hits(tiles)

        # Parcours des éléments détectés
        for tile in collisions:

            # Si le joueur se déplace vers le bas
            if self.velocity_y > 0:

                # Repositionnement du joueur au-dessus de l'obstacle
                self.position_y = tile.rect.top - self.rect.h
                self.rect.y = self.position_y

            # Si le joueur se déplace vers le haut
            elif self.velocity_y < 0:

                # Repositionnement du joueur en dessous de l'obstacle
                self.position_y = tile.rect.bottom
                self.rect.y = self.position_y
