# 🔍 Application de Détection de Fuites & Maintenance Prédictive

## 📋 Description
Application web Flask pour la détection de fuites d'eau et la maintenance prédictive utilisant des modèles de machine learning.

## 🚀 Installation et Démarrage

### 1. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 2. Lancer l'application
```bash
python app.py
```

### 3. Accéder à l'application
Ouvrir votre navigateur et aller sur : **http://127.0.0.1:5000**

## 📊 Fonctionnalités

### 🔧 API Endpoints
- **POST /api/predict** : Faire une prédiction avec les features
- **GET /api/historique** : Récupérer l'historique des prédictions

### 💻 Interface Web
- Formulaire de saisie des features
- Affichage des résultats en temps réel
- Graphiques d'historique des prédictions
- Alertes visuelles pour les fuites et maintenance

## 📁 Structure du Projet
```
/Hackaton Redal/
├── app.py                          # Application Flask principale
├── mon_modele1.pkl                 # Modèle de détection de fuites
├── modele_maintenance_pred.pkl     # Modèle de maintenance prédictive
├── requirements.txt                # Dépendances Python
├── historique_predictions.csv      # Historique des prédictions
├── static/
│   └── script.js                   # JavaScript front-end
└── templates/
    └── index.html                  # Template HTML
```

## 🎯 Utilisation

### 1. Saisir les données
- Entrer les valeurs pour Feature 1 et Feature 2
- Cliquer sur "🚀 Prédire"

### 2. Interpréter les résultats
- **Fuite détectée** : OUI/NON avec alerte visuelle
- **Maintenance prédite** : OUI/NON avec alerte visuelle

### 3. Visualiser l'historique
- Graphique en temps réel des prédictions
- Évolution des détections de fuites et maintenance

## ⚠️ Alertes
- **🚨 Rouge** : Fuite détectée
- **⚠️ Orange** : Maintenance requise
- **✅ Vert** : Tout est normal

## 🔧 Configuration
Les modèles sont automatiquement chargés au démarrage de l'application. Assurez-vous que les fichiers `.pkl` sont présents dans le dossier racine.

## 📈 Données
L'historique des prédictions est sauvegardé dans `historique_predictions.csv` et peut être utilisé pour des analyses ultérieures.

## 🛠️ Développement
Pour ajouter de nouvelles fonctionnalités :
1. Modifier `app.py` pour les endpoints API
2. Modifier `templates/index.html` pour l'interface
3. Modifier `static/script.js` pour les interactions

## 📞 Support
En cas de problème, vérifiez :
- Que tous les fichiers `.pkl` sont présents
- Que les dépendances sont installées
- Les logs de l'application Flask 