# Dashboard de Détection de Fuites d'Eau - Interface Web Flask

## Description

Cette application web Flask permet de visualiser et analyser les données de détection de fuites d'eau à travers une interface moderne et interactive. Elle affiche des graphiques, des statistiques et des alertes en temps réel.

## Fonctionnalités

- 📊 **Statistiques globales** : Nombre total de mesures, anomalies détectées, taux d'anomalies, débit moyen
- 📈 **Graphiques interactifs** : Évolution des débits dans le temps avec détection d'anomalies
- 📅 **Analyse mensuelle** : Proportion d'anomalies par mois
- ⚠️ **Alertes en temps réel** : Affichage des anomalies récentes avec niveau de risque
- 🔮 **Prédictions** : Probabilités de fuite futures (si disponibles)

## Installation

### 1. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 2. Structure des fichiers

Assurez-vous que votre structure de fichiers est la suivante :

```
votre_projet/
├── app.py                    # Application Flask principale
├── requirements.txt          # Dépendances Python
├── templates/
│   └── index.html           # Interface web
├── data/
│   └── debit_depart_R1_debit_In_1_IN_2_anomalies.csv  # Données CSV
└── models/
    └── mon_modele1.pkl      # Modèle de détection (optionnel)
```

### 3. Préparer les données

Votre fichier CSV doit contenir les colonnes suivantes :
- `formatted_timestamp` : Timestamp formaté
- `value` : Valeur du débit
- `anomaly` : Indicateur d'anomalie (-1 pour anomalie, 1 pour normal)
- `proba_fuite` : Probabilité de fuite (optionnel)

## Utilisation

### 1. Démarrer l'application

```bash
python app.py
```

### 2. Accéder à l'interface

Ouvrez votre navigateur et allez à l'adresse :
```
http://localhost:5000
```

## API Endpoints

L'application expose plusieurs endpoints API :

### GET `/api/stats`
Récupère les statistiques globales
```json
{
  "total_mesures": 10000,
  "anomalies_detectees": 150,
  "pourcentage_anomalies": 1.5,
  "debit_moyen": 45.2,
  "debit_max": 120.5,
  "debit_min": 10.1
}
```

### GET `/api/anomalies`
Récupère les données pour les graphiques de débit et anomalies
```json
{
  "timestamps": ["2023-01-01 10:00:00", ...],
  "debits": [45.2, 46.1, ...],
  "anomalies": [false, true, ...],
  "anomaly_points": [...]
}
```

### GET `/api/anomalies-mensuelles`
Récupère les proportions d'anomalies par mois
```json
{
  "mois": ["2023-01", "2023-02", ...],
  "proportions": [1.2, 1.8, ...]
}
```

### GET `/api/probabilites`
Récupère les probabilités de fuite (si disponibles)
```json
{
  "timestamps": ["2023-01-01 10:00:00", ...],
  "probabilites": [0.1, 0.3, ...]
}
```

### GET `/api/recent-anomalies`
Récupère les anomalies récentes
```json
[
  {
    "timestamp": "2023-12-01 15:30:00",
    "debit": 85.6,
    "seuil_depasse": true
  }
]
```

## Personnalisation

### Modifier le design

Le design est défini dans le fichier `templates/index.html` avec CSS intégré. Vous pouvez :

1. Changer les couleurs du thème
2. Modifier la disposition des éléments
3. Ajouter de nouveaux graphiques
4. Personnaliser les icônes et styles

### Ajouter de nouvelles fonctionnalités

1. **Nouveaux endpoints** : Ajoutez des routes dans `app.py`
2. **Nouveaux graphiques** : Utilisez Chart.js pour créer de nouveaux visualisations
3. **Alertes** : Implémentez un système de notifications en temps réel
4. **Export** : Ajoutez des fonctionnalités d'export PDF/Excel

## Dépannage

### Erreur de chargement des données
- Vérifiez que le fichier CSV existe dans le dossier `data/`
- Assurez-vous que les colonnes requises sont présentes
- Vérifiez les permissions de lecture du fichier

### Erreur de port
Si le port 5000 est occupé, modifiez la ligne dans `app.py` :
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Changez le port
```

### Problèmes de performance
- L'application limite automatiquement les données à 1000 points pour les graphiques
- Pour de meilleures performances, considérez l'utilisation d'une base de données

## Technologies utilisées

- **Backend** : Flask (Python)
- **Frontend** : HTML5, CSS3, JavaScript
- **Graphiques** : Chart.js
- **Icônes** : Font Awesome
- **Données** : Pandas, NumPy

## Support

Pour toute question ou problème, vérifiez :
1. Les logs de l'application dans la console
2. La console du navigateur pour les erreurs JavaScript
3. Les permissions des fichiers et dossiers 