from collections import deque #C'est le même que dans le TP sur les listes chaînées (je crois).
import pygame
import pygame.freetype #Pour la taille de la police d'écriture.

pygame.init()  

MAX_POINTS = 100 # Pour les simulations longues et pour faire un graphe glissant, comme dans le gestionnaire des tâhces (à voir pour rajouter un cruseur horizontale pour défiler).
tampon = deque(maxlen=MAX_POINTS)


COULEUR_FOND = (240, 240, 240)
COULEUR_INFECTES = (240, 40, 40)
COULEUR_SAINS = (200, 200, 200)
COULEUR_BORDURE = (110, 118, 132)

POLICE_GRAPHE = pygame.font.SysFont("arial", 24)

def graphe_evolution_draw(screen, population, evolution):
    tampon.clear()
    tampon.extend(evolution[-MAX_POINTS:]) # Pas du tout pensé pour plusieurs virus : A adapter.

    # Fond du graphique
    rect_graphe = pygame.Rect(70, 70, 1280, 640)
    pygame.draw.rect(screen, COULEUR_FOND, rect_graphe)

    #Numéros verticale.
    dessin_graph_verticale(screen, population, rect_graphe)

    n = len(tampon)
    if n >= 2:
        pas_x = rect_graphe.width / (MAX_POINTS - 1) 

        pts_infectes = []
        pts_total = []

        for i, (_jour, nb_infectes) in enumerate(tampon): # Pas du tout pensé pour plusieurs virus : A adapter.
            sains = population - nb_infectes
            
            # Abscisse x :
            x = rect_graphe.left + i * pas_x

            y_infectes = rect_graphe.bottom - (nb_infectes / population) * rect_graphe.height
            y_total = rect_graphe.bottom - ((nb_infectes + sains) / population) * rect_graphe.height

            pts_infectes.append((x, y_infectes))
            pts_total.append((x, y_total))
            
            #Numéros horizontale.
            dessin_graph_horizontale(i, _jour, pas_x, rect_graphe, screen, n)

        x_debut = pts_infectes[0][0]
        x_fin = pts_infectes[-1][0]
        #A reprendre pour adapter à plusieurs virus.
        polygone_sains = pts_total + list(reversed(pts_infectes))
        pygame.draw.polygon(screen, COULEUR_SAINS, polygone_sains)

        polygone_infecte = (pts_infectes + [(x_fin, rect_graphe.bottom), (x_debut, rect_graphe.bottom)])
        pygame.draw.polygon(screen, COULEUR_INFECTES, polygone_infecte)

        # Ligne de séparation nette entre les zones. A adapter pour plusieurs virus.
        pygame.draw.lines(screen, (220, 225, 235), False, pts_infectes, 2)

    #On dessine aussi le jour 0 au début :
    txt_j_0 = POLICE_GRAPHE.render("0", True, (255, 255, 255))
    screen.blit(txt_j_0, (rect_graphe.left, rect_graphe.top + rect_graphe.height))

    # Bordure du graphe.
    pygame.draw.rect(screen, COULEUR_BORDURE, rect_graphe, 2)

def dessin_graph_horizontale(i, _jour, pas_x, rect_graphe, screen, n):

    if _jour % 5 == 0:
        x = rect_graphe.left + i * pas_x
        numero_jour = POLICE_GRAPHE.render(str(_jour), True, (255, 255, 255))
        label_rect = numero_jour.get_rect(centerx=int(x), top=rect_graphe.bottom,)
        screen.blit(numero_jour, label_rect)
    print(tampon[-1][0])
    if tampon[-1][0] % 5 > 1: #[-1] renvoie le dernier tableau du tableau.
        x_fin = rect_graphe.left + (n - 1) * pas_x
        texte_jour__actuel = POLICE_GRAPHE.render(str(tampon[-1][0]), True, (100, 230, 100))
        actuel_rect = texte_jour__actuel.get_rect(centerx=int(x_fin), top=rect_graphe.bottom,)
        screen.blit(texte_jour__actuel, actuel_rect)

def dessin_graph_verticale(screen, population, rect_graphe):
    pas_y = 20
    for val in range(0, population + 1, pas_y):
        if val == 0: #Le 0 fait moche.
            continue
        ratio = val / population
        txt_nombre = POLICE_GRAPHE.render(str(val), True, (255, 255, 255))
        screen.blit(txt_nombre, (rect_graphe.left-30, rect_graphe.bottom - ratio * rect_graphe.height)) # le "-30", c'est pour la marge.