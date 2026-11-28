from random import randint

class Monstre():
    def __init__(self, nom, degats, hp):
        '''
            Propriétés des monstres :
                * self.Nom : nom du monstre
        '''
        self.Nom = nom
        self.Degats = degats
        self.Hp = hp
        
    def est_mort(self):
        if self.Hp <= 0 :
            return True
        else : 
            return False
    
    """    
    def etat_rage(self):
        if self.Hp == self.Hp/2:
            return True
        else:
            return False
    """
    
class Arbre():
    NomRacine = "Colline"
    
    def __init__(self, nom, monstre, cheminG = None, cheminD = None):     
        '''
            Propriétés de l'arbre :
                * self.Nom : Nom du lieu (noeud)
                * self.Monstre : Monstre habitant en ce lieu
                * self.CheminG : Le chemin de gauche (fils gauche)
                * self.CheminD : le chemin de droite (fils droite)
        '''
        self.Nom = nom
        self.Monstre = monstre
        self.CheminG = cheminG
        self.CheminD = cheminD               

    def ChercherPosition(self, lieu):
        '''
            Paramètres :
                lieu : chaîne de caractère indiquant un lieu
            Résultat :
                Renvoie le noeud de l'arbre correspondant au lieu 
                cherché, en réalisant une recherche récursive partant 
                du noeud courant.
        '''
        if lieu == self.Nom:
            return self
        
        else:
            if self.CheminG != None:
                resultat = self.CheminG.ChercherPosition(lieu)
                if resultat != None:
                    return resultat
                
            if self.CheminD != None:
                resultat = self.CheminD.ChercherPosition(lieu)
                if resultat != None:
                    return resultat
                
        return None      
    
    def ChercherParent(self, lieu):
        '''
            Paramètres :
                lieu : chaîne de caractère indiquant un lieu
            Résultat :
                Renvoie le noeud parent du noeud de l'arbre correspondant 
                au lieu cherché, en réalisant une recherche récursive partant 
                du noeud courant.
        '''
        if self.CheminG == None or self.CheminD == None:
            return None
        
        if lieu == self.CheminG.Nom or lieu == self.CheminD.Nom:
            return self
        
        else:
            if self.CheminG != None:
                resultat = self.CheminG.ChercherParent(lieu)
                if resultat != None:
                    return resultat
            if self.CheminD != None:
                resultat = self.CheminD.ChercherParent(lieu)
                if resultat != None:
                    return resultat
        
        
        
class Joueur():
    def __init__(self):
        '''
            Propriétés du joueur :
                * self.Position : chaîne de caractères indiquant le
                lieu actuel du joueur
        '''
        self.Position = Arbre.NomRacine      
        self.Hp = 100
        self.Energie = 120
        self.Degats = 30
        
            
        
class Jeu():
    def __init__(self):
        '''
            Propriétés du jeu :
                * self.Joueur : le joueur actuel
                * self.Arbre : l'arbre sur lequel il évolue
                * self.Images : mise en cache des images utilisées dans le projet
        '''
        self.Joueur = Joueur()     
        self.Arbre = nouvel_arbre()        
        self.Images = self.ChargerImages()
        self.Temps_initial = millis()
        self.Victoire = 0
        self.Temps_loot = millis()
        self.Num_loot = 0
        
    def ChargerImages(self):  
        '''
            Résultat :
                Renvoie un dictionnaire dont les clés sont les noms des images chargées,
                et les valeurs sont les images utilisables pour l'affichage sur Processing.
                Le dictionnaire contient tous les monstres du projet, ainsi que les flèches de
                Droite, de Gauche et du Haut.
                
                Exemple d'utilisation si on affecte le résultat à d :
                    image(d['Albert'], 100, 100)
        '''    
        images = dict()
        # Dossier des images de monstre
        dossier_images = "images/monstres/"
        for nom in ["Albert", "Barnabe", "Richard", "Bernie", "Bob", "Boris", "Celia", "Dolores", "Edgar", "Edith", "Eve", "Georges", "Gina", "Hubert", "Leon", "Lucien", "Milo", "Molly", "Nestor", "Opus", "Peter", "Sam", "Zachary", "Zed"]:
            images[nom] = loadImage(dossier_images + nom + ".png")
            images[nom].resize(200, 243);
            
        # Dossier des flèches
        dossier_images = "images/fleches/"
        for nom in ["droite", "gauche", "haut"]:
            images[nom] = loadImage(dossier_images + nom + ".png")
            images[nom].resize(70, 70);
            
        return images       

    def PositionJoueur(self):
        '''
           Résultat : 
            Renvoie la position du joueur dans l'arbre.
            L'objet renvoyé est de type Arbre.
        '''
        return self.Arbre.ChercherPosition(self.Joueur.Position)
    
    def ArbreParent(self):
        '''
           Résultat : 
            Renvoie le parent de la position du joueur dans l'arbre.
            L'objet renvoyé est de type Arbre.
        '''
        return self.Arbre.ChercherParent(self.Joueur.Position)

def setup():
    global jeu
    size(1024, 768)
    background(255)
    jeu = Jeu()

    
def draw():
    global jeu
    afficher_interface(jeu)
    
    
    
    
    
        

def keyReleased():
    global jeu        
    pos = jeu.PositionJoueur()
    
    if keyCode == 38 and jeu.Joueur.Hp > 0: # HAUT
        parent = jeu.ArbreParent()
        if parent is not None:
            jeu.Joueur.Position = parent.Nom  # Déplace le joueur au parent   
        
    if keyCode == 37 and jeu.Joueur.Hp > 0: # GAUCHE
        if pos.CheminG is not None:
            jeu.Joueur.Position = pos.CheminG.Nom  # Déplace le joueur au fils gauche
            
    if keyCode == 39 and jeu.Joueur.Hp > 0: # DROITE
        if pos.CheminD is not None:
            jeu.Joueur.Position = pos.CheminD.Nom  # Déplace le joueur au fils droit
            
    if keyCode == 32 and pos.Monstre.Hp > 0 and jeu.Joueur.Hp > 0: # ESPACE > Attaque de base
        if jeu.Joueur.Hp > pos.Monstre.Degats:
            pos.Monstre.Hp = pos.Monstre.Hp - jeu.Joueur.Degats
            jeu.Joueur.Hp = jeu.Joueur.Hp - pos.Monstre.Degats
            
        else:
            pos.Monstre.Hp = pos.Monstre.Hp - jeu.Joueur.Degats
            jeu.Joueur.Hp = jeu.Joueur.Hp - jeu.Joueur.Hp
        
        if pos.Monstre.est_mort() == True: 
            jeu.Temps_loot = millis()
            jeu.Num_loot = randint(1, 3)
            if jeu.Num_loot == 2:
                jeu.Joueur.Hp = jeu.Joueur.Hp + randint(10, 30)
            if jeu.Num_loot == 3:
                jeu.Joueur.Energie = jeu.Joueur.Energie + randint(5, 20)
                
            
        
    if keyCode == 83 and jeu.Joueur.Energie >= 15 and jeu.Joueur.Hp > 0: # S > Soin
        jeu.Joueur.Hp = jeu.Joueur.Hp + randint(10, 30)
        jeu.Joueur.Energie = jeu.Joueur.Energie - 15
    
    if keyCode == 66 and jeu.Joueur.Energie >= 40 and jeu.Joueur.Hp > 0: # B > Boost de Dégats
        jeu.Joueur.Degats = jeu.Joueur.Degats + randint(5, 10)
        jeu.Joueur.Energie = jeu.Joueur.Energie - 40
        
    if keyCode == 76 and jeu.Joueur.Energie >= 10 and pos.Monstre.Hp > 0 and jeu.Joueur.Hp > 0: # L
        pos.Monstre.Hp = pos.Monstre.Hp - 20
        jeu.Joueur.Energie = jeu.Joueur.Energie - 10
        
        if pos.Monstre.est_mort() == True:
            jeu.Temps_loot = millis()
            jeu.Num_loot = randint(1, 3)
            if jeu.Num_loot == 2:
                jeu.Joueur.Hp = jeu.Joueur.Hp + randint(10, 30)
            if jeu.Num_loot == 3:
                jeu.Joueur.Energie = jeu.Joueur.Energie + randint(5, 20)
    
    if keyCode == 27 and jeu.Joueur.Hp <= 0: # ECHAP pour quitter le jeu suite à un game over
        exit()

    if keyCode == 69 and jeu.Joueur.Energie >= 30 and pos.Monstre.Hp > 0 and jeu.Joueur.Hp > 0: # E
        jeu.Joueur.Hp = jeu.Joueur.Hp - 10
        pos.Monstre.Hp = pos.Monstre.Hp - 50
        jeu.Joueur.Energie = jeu.Joueur.Energie - 25
        
        if pos.Monstre.est_mort() == True:
            jeu.Temps_loot = millis()
            jeu.Num_loot = randint(1, 3)
            if jeu.Num_loot == 2:
                jeu.Joueur.Hp = jeu.Joueur.Hp + randint(10, 30)
            if jeu.Num_loot == 3:
                jeu.Joueur.Energie = jeu.Joueur.Energie + randint(5, 20)
            
def nouvel_arbre():
    '''
        Résultat :
            Renvoie une instance de la classe Arbre
            contenant le monde dans lequel le joueur évoluera.
    '''
    Salle_De_Boss = Arbre("Salle De Boss", Monstre("Bob",20,100), None, None)
    mimic = Arbre("salle de mimic", Monstre("Eve",20,65),None,None)
    tombe = Arbre("Tombe", Monstre("Hubert",20,65),None, None)
    Rien = Arbre("Cul de sac pnj " , Monstre("Gina", 1 , 1), None, None)
    cimetiere = Arbre("Cimetiere", Monstre("Bernie", 10, 60), tombe, Rien)
    grotte = Arbre("Grotte", Monstre("Boris", 10, 60), Salle_De_Boss, mimic)
    vallee = Arbre("Vallee", Monstre("Celia", 5, 45), cimetiere, grotte)
    
    Usine_Chimique = Arbre("Usine Chimique", Monstre("Barnabe",10,60),None,None)
    auberge = Arbre("Auberge", Monstre("Richard",10,30),None,None)
    Secret = Arbre("Chambre secret", Monstre("Georges", 10, 30), None, None)
    OP = Arbre("portaille", Monstre("Celia", 8, 50), None, None)
    chemin = Arbre("Chemin", Monstre("Dolores", 8, 50), auberge, Usine_Chimique)
    maison = Arbre("Maison", Monstre("Edgar", 5, 45), OP, Secret)
    buisson = Arbre("Buisson", Monstre("Edith", 5, 45), maison, chemin)
    
    Colline = Arbre("Colline", Monstre("Albert", 5, 40), buisson, vallee)
    return Colline

    
        
    
def player_hp_bar(jeu):
    stroke(0)
    strokeWeight(2)
    fill(255, 51, 178)
    rect(100, 515, 200, 30, 10)
    stroke(0)
    fill(0)
    circle(87, 529, 70)
    rotate(radians(45))
    stroke(255, 51, 178)
    fill(255, 51, 178)
    rect(424, 300, 31.75, 31.75, 10)
    rotate(radians(-45))
    circle(77, 526, 29.5)
    circle(98, 526, 29.5)
    
    fill(0)
    textSize(25)
    text("HP", 71, 592)
    
    if jeu.Joueur.Hp <= 0:
        jeu.Joueur.Hp = 0
    if jeu.Joueur.Hp >= 100:
        jeu.Joueur.Hp = 100
    text(jeu.Joueur.Hp, 130, 540)

def player_energie_bar(jeu):
    stroke(0)
    strokeWeight(2)
    fill(51, 252, 255)
    rect(100, 635, 200, 30, 10)
    stroke(0)
    fill(0)
    circle(87, 650, 70)
    fill(51, 252, 255)
    triangle(87, 672, 67, 637, 107, 637)
    
    fill(0)
    textSize(25)
    text("Energie", 45, 713)
    if jeu.Joueur.Energie <= 0:
        jeu.Joueur.Energie = 0
    if jeu.Joueur.Energie >= 120:
        jeu.Joueur.Energie = 120
    text(jeu.Joueur.Energie, 130, 660)
    
def mob_hp_bar(jeu):
    pos = jeu.PositionJoueur()
    stroke(0)
    strokeWeight(2)
    fill(255, 0, 0)
    rect(412, 400, 200, 30, 10)
    stroke(0)
    fill(0)
    circle(412, 415, 70)
    fill(255, 0, 0)
    circle(412, 415, 30)
    
    fill(0)
    textSize(25)
    if pos.Monstre.Hp <= 0:
        text(0, 455 ,425)
    else:
        text(pos.Monstre.Hp, 455 ,425)
 
def afficher_timer(jeu):
    stroke(255, 178, 51)
    fill(255, 178, 51)
    rect(25, 25, 265, 75, 10)
    stroke(255, 233, 51)
    fill(255, 233, 51)
    strokeWeight(8)
    fill(0)
    rect(20, 20, 250, 65, 10)
    strokeWeight(3)
    fill(255, 233, 51)
    rect(45, 30, 20, 20, 5)
    fill(0)
    circle(55, 55, 40)
    fill(255, 233, 51)
    circle(55, 56, 7)
    rect(53, 55, 2, -12, 10)
    rect(53, 55, 11, 2, 10)
    
    t = millis() - jeu.Temps_initial
    t_secondes = t / 1000 % 60
    t_minutes = t / 1000 / 60
    t_millisecondes = t / 10 % 100
    fill(255, 233, 51)
    textSize(35)
    text("0" + str(t_minutes) + ":" + str(t_secondes) + ":" + str(t_millisecondes), 98, 65)
    
    
def afficher_competences():
    stroke(10, 29, 110)
    strokeWeight(6)
    fill(255)
    rect(450, 500, 510, 175, 10)
    fill(0)
    textSize(20)
    text("[ESPACE] - Attaque basique", 460, 530)
    text(" - 0 Energie", 827, 530)
    
    text("[<, >, ^] - Deplacement", 460, 555)
    text(" - 0 Energie", 827, 555)
    
    text("[s] - Soin (+ 10~30 hp)", 460, 580)
    text(" - 15 Energie", 827, 580)
    
    text("[b] - Boost de Degats (+ 5~10 dgts)", 460, 605)
    text(" - 40 Energie", 827, 605)
    
    text("[l] - Lance du Chaos", 460, 630)
    text(" - 10 Energie", 827, 630)
    
    text("[e] - Explosion du Chaos", 460, 655)
    text(" - 25 Energie", 827, 655)
    
    
def afficher_lieu_actuel(jeu):
    pos = jeu.PositionJoueur()
    stroke(10, 29, 110)
    strokeWeight(3)
    fill(255)
    rect(700, 75, 250, 75, 10)
    fill(0)
    textSize(37)
    text(pos.Nom, 725, 125) 
    textSize(30)
    text("Lieu actuel :", 723, 55) 
    
def afficher_fleches(jeu):
    pos = jeu.PositionJoueur()
    
    if jeu.Arbre.ChercherParent(pos.Nom) != None:
        image(jeu.Images['haut'], 480, 65)
        text(jeu.Arbre.ChercherParent(pos.Nom).Nom, 440, 50)
        
    if pos.CheminG != None:
        image(jeu.Images['gauche'], 230, 300)
        text(pos.CheminG.Nom, 180, 400)
        
    if pos.CheminD != None:
        image(jeu.Images['droite'], 700, 300)
        text(pos.CheminD.Nom, 730, 400)
    
    
def afficher_monstre(jeu):
    pos = jeu.PositionJoueur()
    if pos.Monstre.est_mort() == False:
        if pos.Monstre:
            monstre = pos.Monstre
            image(jeu.Images.get(monstre.Nom, jeu.Images[jeu.Arbre.Monstre.Nom]), 412, 135)
   
    
        
def afficher_game_over(jeu):
    if jeu.Joueur.Hp <= 0:
        background(0)
        textSize(50)
        stroke(230, 23, 23)
        fill(0)
        rect(356, 225, 302, 125, 10)
        fill(230, 23, 23)
        text("GAME OVER", 363, 300)
        textSize(20)
        text("Appuyer sur Echap pour quitter", 355, 400)
        
        
     

def afficher_instructions(jeu):
    pos = jeu.PositionJoueur()
    
    if jeu.Arbre.ChercherParent(pos.Nom) == None: # Affiche le but du jeu à la racine de l'arbre
        stroke(0)
        fill(0)
        rect(345, 55, 320, 55, 10)
        textSize(22)
        fill(5, 252, 226)
        text("Detruisez tous les monstres", 358, 80)
        text("le plus vite possible !", 388, 100)
        
        
def afficher_victoire(jeu):
    pos = jeu.PositionJoueur()
    if pos.Monstre.Hp <= 0:
        jeu.Victoire = jeu.Victoire + 1

    if jeu.Victoire == 2:
        exit()   
        
            
def afficher_loot(jeu):
    pos = jeu.PositionJoueur()
    if pos.Monstre.est_mort() == True:
        t_affiche = millis() - jeu.Temps_loot
        if jeu.Num_loot == 1:
            if t_affiche < 2000:
                fill(0)
                textSize(22)
                text("RIEN !", 500, 250)
        if jeu.Num_loot == 2:
            if t_affiche < 2000:
                fill(0)
                textSize(22)
                text("EXTRA HP !", 412, 250)
        if jeu.Num_loot == 3:
            if t_affiche < 2000:
                fill(0)
                textSize(22)
                text("EXTRA Energie !", 412, 250)
    

def afficher_interface(jeu):      
    # Fond
    background(255)
    
    # Barre de vie du joueur
    player_hp_bar(jeu)
    
    # Barre d'énergie spéciale du joueur
    player_energie_bar(jeu)
    
    # Affiche le monstre du lieu correspondant
    afficher_monstre(jeu)
    
    # Barre de vie des monstres
    mob_hp_bar(jeu)
    
    # Affiche le Timer
    afficher_timer(jeu)
    
    # Affiche les skills
    afficher_competences()
    
    # Affiche le titre du jeu
    afficher_lieu_actuel(jeu)
    
    # Afficher les flèches SI on peut se déplacer dans la direction indiquée par les flèches
    afficher_fleches(jeu)
    
    #afficher_victoire(jeu)
    
    # Affiche l'écran de game over lorsque le joueur n'a plus d'hp
    afficher_game_over(jeu)
    
    # Affiche le but du jeu à la racine de l'arbre
    afficher_instructions(jeu)
    
    afficher_loot(jeu)
