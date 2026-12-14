# Scoring de risque de crédit

Application de scoring du risque de crédit des entreprises. Un modèle de machine learning (XGBoost) estime la probabilité de défaut d'une entreprise à partir de ses ratios financiers. Une interface web permet de saisir les données, d'obtenir le niveau de risque et de consulter un tableau de bord.

## Fonctionnalités

- Formulaire de saisie des ratios financiers et du secteur d'une entreprise.
- Prédiction : classe de défaut, probabilité et niveau de risque (FAIBLE, MODÉRÉ, ÉLEVÉ, CRITIQUE).
- Tableau de bord : nombre d'entreprises, taux de risque, secteurs à risque, graphiques par secteur, groupe et engagement.
- Réentraînement quotidien du modèle avec Airflow.
- Supervision de l'API avec Prometheus et Grafana.

## Architecture

| Composant | Technologies | Rôle |
|---|---|---|
| Frontend | Next.js 15, React 19, TypeScript, Tailwind CSS, Recharts | Interface utilisateur |
| API | FastAPI | Prédiction, tableau de bord, métriques |
| Modèle | XGBoost, scikit-learn | Classification du risque de défaut |
| Orchestration | Airflow (LocalExecutor, PostgreSQL) | Entraînement et évaluation quotidiens |
| Supervision | Prometheus, Grafana | Suivi de l'API |

## Structure du projet

```
.
├── app/                    # Pages et routes Next.js
├── components/             # Composants React (formulaire, graphiques, tableaux)
├── backend/
│   ├── main.py             # API FastAPI
│   ├── ml_pipeline/        # Entraînement et évaluation du modèle
│   ├── airflow/dags/       # DAG Airflow
│   ├── dataset/            # Données Excel
│   ├── models/             # model.pkl et sector_encoder.pkl
│   ├── docker-compose.yml
│   └── prometheus.yml
└── package.json
```

## Prérequis

- Node.js 18 ou plus
- Python 3.10 ou plus
- Docker (optionnel, pour la stack complète)

## Installation et lancement

### Frontend

```bash
npm install
npm run dev
```

L'interface est disponible sur http://localhost:3000.

### Backend (API)

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

L'API doit tourner sur le port 8000, car le frontend l'appelle à cette adresse.

### Entraînement du modèle

```bash
cd backend
python ml_pipeline/model_pipeline.py
```

Cette commande génère `models/model.pkl` et `models/sector_encoder.pkl`.

### Stack Docker

```bash
cd backend
docker build -t fastapi-app -f dockerfile .
docker compose up --build
```

| Service | URL |
|---|---|
| API | http://localhost:8000 |
| Airflow | http://localhost:8081 (identifiants par défaut : `admin` / `admin`) |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

## Endpoints de l'API

| Méthode | Route | Description |
|---|---|---|
| POST | `/form` | Renvoie `prediction`, `probability`, `risk_level` et `secteur` |
| GET | `/dashboard` | Renvoie la liste des entreprises et les statistiques globales |
| GET | `/metrics` | Métriques Prometheus |

### Niveaux de risque

| Probabilité de défaut | Niveau |
|---|---|
| < 0,3 | FAIBLE |
| 0,3 à 0,6 | MODÉRÉ |
| 0,6 à 0,8 | ÉLEVÉ |
| ≥ 0,8 | CRITIQUE |

### Secteurs acceptés

AGRICULTURE, AUTRES INDUSTRIES, AUTRES SERVICES (HORS COMMERCE ET SANTÉ), BTP, COMMERCE, HUILERIES, INDUSTRIES AGROALIMENTAIRES, INDUSTRIES MÉCANIQUES ET ÉLECTRIQUES, INDUSTRIES PHARMACEUTIQUES, PROMOTION IMMOBILIERE, SANTÉ, TÉLÉCOM ET TIC, TOURISME.

## Points d'attention

- Les identifiants Postgres et Airflow sont écrits en clair dans `docker-compose.yml`. À externaliser dans un fichier `.env` avant tout déploiement.
- Le frontend appelle `http://localhost:8000` en dur. Pour un déploiement, utilise une variable d'environnement.
- L'API accepte toutes les origines (CORS `*`). À restreindre en production.
