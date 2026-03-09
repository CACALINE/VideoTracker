BESOIN 1: Enregistrer les données acquises lors du pointage dans un fichier au format csv

EXIGENCE:
Les données brutes sont enregistrées lorsque l'utilisateur appuie sur Echap ou lorsque la dernière image de la vidéo est atteinte.
Lorsque les données brutes sont enregistrées, le logiciel ouvre un explorateur de fichier (par défaut à C:/document/BDS).
Les données brutes sont transférées dans le fichier "csv" de façon (x, y, echelle).


TACHE:
Les données sont exportées et enregistrées dans un format "csv".
On utilisera la méthode "export_to_csv" de la classe FileRepo pour exporter le tableau.
La classe Point va retourner l'ensemble (x, y, echelle) d'un point.
L'échelle est arrondie à un dixième près.

BESOIN 2: Collecter des informations sur l'utilisateur

EXIGENCE:
Enregistrer les donnees pertinentes sur l'utilisateur lorsque l'application est lancee.

