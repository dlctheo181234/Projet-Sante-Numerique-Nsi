from collections import deque #C'est le même que dans le TP sur les listes chaînées (je crois).
import pygame

MAX_POINTS = 100 # Pour les simulations longues et pour faire un graphe glissant, comme dans le gestionnaire des tâhces (à voir pour rajouter un cruseur horizontale pour défiler).
tampon = deque(maxlen=MAX_POINTS)


COULEUR_FOND = (240, 240, 240)
COULEUR_INFECTES = (240, 40, 40)
COULEUR_SAINS = (200, 200, 200)
COULEUR_BORDURE = (110, 118, 132)

def graphe_evolution_draw(screen, population, evolution):
    tampon.clear()
    tampon.extend(evolution[-MAX_POINTS:]) # Pas du tout pensé pour plusieurs virus : A adapter.

    # Fond du graphique
    rect_graphe = pygame.Rect(40, 20, 1280, 640)
    pygame.draw.rect(screen, COULEUR_FOND, rect_graphe)

    n = len(tampon)
    if n >= 2:
        pas_x = rect_graphe.width / (MAX_POINTS - 1) 

        pts_infectes = []
        pts_total = []

        for i, (_jour, nb_infectes) in enumerate(tampon): # Pas du tout pensé pour plusieurs virus : A adapter.
            sains = population - nb_infectes
            
            # Abscisse x répartie sur la largeur du tampon visible
            x = rect_graphe.left + i * pas_x

            y_infectes = rect_graphe.bottom - (nb_infectes / population) * rect_graphe.height
            y_total = rect_graphe.bottom - ((nb_infectes + sains) / population) * rect_graphe.height

            pts_infectes.append((x, y_infectes))
            pts_total.append((x, y_total))

        x_debut = pts_infectes[0][0]
        x_fin = pts_infectes[-1][0]
        #A reprendre pour adapter à plusieurs virus.
        polygone_sains = pts_total + list(reversed(pts_infectes))
        pygame.draw.polygon(screen, COULEUR_SAINS, polygone_sains)

        polygone_infecte = (pts_infectes + [(x_fin, rect_graphe.bottom), (x_debut, rect_graphe.bottom)])
        pygame.draw.polygon(screen, COULEUR_INFECTES, polygone_infecte)

        # Ligne de séparation nette entre les zones. A adapter pour plusieurs virus.
        pygame.draw.lines(screen, (220, 225, 235), False, pts_infectes, 2)

    # Bordure du graphe.
    pygame.draw.rect(screen, COULEUR_BORDURE, rect_graphe, 2)