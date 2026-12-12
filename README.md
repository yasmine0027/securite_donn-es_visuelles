Sécurité des Données Visuelles – Tatouage Numérique (DCT)

Projet en Python dédié à la protection et à la vérification d'intégrité des images numériques par tatouage invisible (watermarking) dans le domaine fréquentiel via la Transformée en Cosinus Discrète (DCT), accompagné d'une batterie de tests de robustesse face aux attaques courantes.

Fonctionnalités principales

• Insertion de tatouage (watermark.py, dct.py) : Intégration d'une marque invisible dans les coefficients fréquentiels de l'image afin de préserver sa qualité visuelle.
• Extraction et vérification : Récupération du tatouage à partir de l'image marquée pour authentifier son origine.
• Simulation d'attaques (attacks.py) : Évaluation de la robustesse du tatouage face à différentes altérations (compression JPEG, ajout de bruit, filtrage, redimensionnement, etc.).
• Outils et métriques (utils.py) : Calcul de la qualité de l'image tatouée (PSNR, MSE) et mesure de fidélité du tatouage extrait.

Structure du projet

```text
├── main.py         # Point d'entrée principal et exécution du scénario complet
├── watermark.py    # Algorithmes d'insertion et d'extraction du tatouage
├── dct.py          # Implémentation de la Transformée en Cosinus Discrète (DCT / IDCT)
├── QIM.py          # Tatouage par modulation d'index de quantification (QIM)
├── attacks.py      # Simulation des attaques de traitement d'image
├── utils.py        # Fonctions utilitaires et calcul des métriques d'évaluation
└── image.tif       # Image de test utilisée pour les expérimentations
```

Afficher le code
Télécharger le diagramme au format SVG

Installation et utilisation

1. Cloner le dépôt :bash
git clone https://github.com/yasmine0027/securite_donn-es_visuelles.git
cd securite_donn-es_visuelles
Utilisez le code avec précaution.
2. Installer les dépendances :bash
pip install numpy opencv-python scipy matplotlib

3. Lancer le projet :bash
python main.py
Utilisez le code avec précaution.

Technologies utilisées

• Langage : Python 3
• Traitement d'image & calcul scientifique : NumPy, OpenCV / SciPy
