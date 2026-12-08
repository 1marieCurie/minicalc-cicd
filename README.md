# MiniCalc — Automated CI/CD Pipeline

## 1. Objectif du projet

Mettre en place un pipeline CI/CD automatisé permettant de tester, construire, publier et déployer une application web Python avec Jenkins et Docker.

MiniCalc est une application de calcul simple permettant de réaliser les quatre opérations arithmétiques fondamentales.

## 2. Technologies utilisées

- Python et Flask
- HTML, CSS et JavaScript
- Pytest
- Git et GitHub
- Jenkins
- Docker et Docker Hub

## 3. Architecture du pipeline

Le pipeline est défini dans un Jenkinsfile versionné sur GitHub et comporte huit étapes :

1. Checkout du code source.
2. Installation des dépendances.
3. Exécution des tests.
4. Construction de l'image Docker.
5. Publication sur Docker Hub.
6. Récupération de l'image publiée.
7. Déploiement du conteneur.
8. Vérification automatique du fonctionnement.

## 4. Structure du projet

```
projet2-cicd/
├── jenkins/
│   └── Dockerfile
├── templates/
│   └── index.html
├── tests/
│   └── test_app.py
├── app.py
├── requirements.txt
├── Dockerfile
├── Jenkinsfile
├── .dockerignore
├── .gitignore
└── README.md
```

## 5. Tests

Les huit tests couvrent les quatre opérations arithmétiques, la division par zéro, les opérations invalides et les routes HTTP de l'application.

```bash
python -m pytest -v
```

## 6. Image Docker

L'image est disponible publiquement sur Docker Hub :

https://hub.docker.com/r/1mariecurie/minicalc

```bash
docker pull 1mariecurie/minicalc:1.0

docker run -d --name minicalc-app \
  -p 127.0.0.1:5001:5000 \
  1mariecurie/minicalc:1.0
```

## 7. Accès à l'application

- MiniCalc : http://localhost:5001
- Health check : http://localhost:5001/health
- Jenkins local : http://localhost:8081

## 8. Sécurité

L'authentification Docker Hub repose sur un Personal Access Token stocké dans Jenkins Credentials. Aucun secret n'est inscrit dans le Jenkinsfile.

## 9. Résultats expérimentaux

| Indicateur | Résultat |
|---|---|
| Stages réussis | 8/8 |
| Tests réussis | 8/8 |
| Tests échoués | 0 |
| Durée du premier pipeline | 2 min 05 s |
| Taille compressée de l'image | 47,31 Mo |
| Health check | OK |

## 10. Limites et améliorations possibles

Le pipeline est déclenché manuellement depuis Jenkins, mais toutes ses étapes sont automatisées.

Des améliorations possibles comprennent le déclenchement automatique après un commit, l'utilisation de tags d'images uniques et la mise en place d'un mécanisme de rollback.

L'exécution locale de Jenkins avec accès au socket Docker et l'utilisation du serveur de développement Flask constituent des simplifications pédagogiques, non adaptées à une configuration de production.

## Conclusion

Ce projet démontre la mise en œuvre d'un pipeline CI/CD complet, depuis le versionnement du code source jusqu'à la vérification automatique de l'application déployée.