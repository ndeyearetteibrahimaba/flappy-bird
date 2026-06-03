# Flappy Bird - Clone Python/Pygame

## Installation

```bash
pip install -r requirements.txt
python main.py
```

## Contrôles

| Touche | Action |
|--------|--------|
| ESPACE / Clic | Sauter / Démarrer |
| P | Pause / Reprendre |
| ECHAP | Quitter la partie |

## Structure

```
flappy_bird/
├── main.py                  # Point d'entrée, App + routing écrans
├── requirements.txt
├── database/
│   ├── database.py          # SQLite init + connexion
│   └── flappy.db            # Généré automatiquement
├── models/
│   ├── user.py              # Authentification (register/login/bcrypt)
│   ├── profile.py           # Profil joueur (coins, diamonds, score)
│   ├── bird.py              # Oiseau (gravité, saut, animation, powerups)
│   ├── pipe.py              # Tuyaux (déplacement, dessin)
│   ├── challenge.py         # Défis et progression
│   ├── shop.py              # Boutique (achats skins/themes)
│   └── powerup.py           # Power-ups (invincibilité, slow, x2)
├── managers/
│   ├── game_manager.py      # Boucle de jeu, état, spawn
│   ├── score_manager.py     # Score et pipes passés
│   └── collision_manager.py # Collisions pipes/sol/plafond/powerups
├── screens/
│   ├── base_screen.py       # Classe de base (boutons, inputs, bg)
│   ├── login_screen.py
│   ├── register_screen.py
│   ├── home_screen.py
│   ├── game_screen.py
│   ├── gameover_screen.py
│   ├── profile_screen.py
│   ├── challenge_screen.py
│   └── shop_screen.py
└── tests/
    └── test_models.py       # 12 tests unitaires
```

## Fonctionnalités

- **Auth** : inscription / connexion / déconnexion avec bcrypt
- **Jeu** : gravité, saut, tuyaux aléatoires, collisions, score
- **Power-ups** : invincibilité ★, ralentissement ⏱, multiplicateur ×2
- **Boutique** : skins (Rouge, Bleu, Or) + thèmes (Nuit, Espace)
- **Défis** : 3 missions avec récompenses coins/diamonds
- **Profil** : stats persistantes (meilleur score, total parties, achievements)
"# flappy-bird" 
