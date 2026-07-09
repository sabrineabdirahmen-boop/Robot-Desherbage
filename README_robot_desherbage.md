# 🌱 Robot Autonome de Désherbage Agricole

Projet académique — Master Robotique Avancée & Intelligence Artificielle, ISET Bizerte

## 📋 Description

Conception d'un robot mobile autonome destiné à la détection de mauvaises herbes en milieu agricole. Le projet couvre l'ensemble du pipeline robotique : modélisation mécanique, export vers un format robotique standard (URDF), simulation physique, et vision par ordinateur pour la détection.

## 🎯 Objectifs

- Concevoir un robot mobile de A à Z (mécanique complète) sous SolidWorks
- Exporter le modèle en URDF pour l'intégrer dans l'écosystème ROS
- Simuler le comportement moteur du robot (déplacements) sous Gazebo/ROS1
- Développer un système de détection de mauvaises herbes par vision par ordinateur (YOLO)

## 🛠️ Technologies utilisées

| Domaine | Outils |
|---|---|
| Conception mécanique | SolidWorks |
| Description robotique | URDF |
| Simulation / Middleware | Gazebo, ROS 1 (sous VirtualBox) |
| Capteurs simulés | Caméra RGB, LiDAR |
| Vision par ordinateur | YOLOv8 |
| Dataset | Roboflow |

## 🏗️ Déroulement du projet

### 1. Modélisation mécanique (SolidWorks)
Conception complète du robot — châssis, roues, structure — entièrement modélisée sous SolidWorks, sans réutiliser de modèle existant.

### 2. Export URDF
Conversion du modèle SolidWorks vers URDF via le plugin **SW2URDF**, l'étape technique la plus délicate du projet : gestion des liens, des joints, et de la cohérence cinématique du modèle pour qu'il soit exploitable par ROS.

### 3. Simulation Gazebo / ROS 1
Intégration du modèle URDF dans Gazebo, avec ROS 1 exécuté dans une machine virtuelle (VirtualBox). Le robot a été testé avec succès en simulation : déplacements avant/arrière, rotations, contrôle moteur fonctionnel.

### 4. Ajout de capteurs simulés (caméra + LiDAR)
Une fois le robot fonctionnel dans Gazebo, une **caméra** et un **capteur LiDAR** ont été ajoutés manuellement dans le fichier URDF (édition XML, plugin `libgazebo_ros_camera.so`) afin de doter le robot de capacités de perception.

### 5. Dataset et entraînement YOLO
- Collecte d'un dataset d'environ **600 images** (plantes saines vs mauvaises herbes)
- Annotation réalisée sur **Roboflow**
- Entraînement d'un modèle **YOLOv8** (via Ultralytics), plusieurs itérations d'entraînement pour tenter d'améliorer les performances

### 6. Tentative d'intégration temps réel caméra + détection (ROS)
Le modèle URDF intègre une **caméra simulée** (plugin Gazebo `libgazebo_ros_camera.so`) ainsi qu'un **capteur LiDAR**. Un nœud ROS (`yolo_camera_node`) a été développé pour s'abonner au flux caméra et exécuter la détection YOLO en temps réel — l'architecture logicielle est cohérente (topics correspondants), mais l'exécution complète en simulation reste **à valider**.

### 7. Intégration de l'environnement (point bloquant)
La création d'un environnement de simulation agricole réaliste (terrain, sol, plantes en 3D) dans Gazebo constitue le principal point bloquant du projet à ce stade — Gazebo étant peu adapté à la modélisation d'environnements naturels/organiques comparé à des environnements industriels standards.

## 📊 Résultats et limites actuelles

**Simulation robotique** : ✅ fonctionnelle — le robot se déplace correctement dans Gazebo (translations et rotations validées)

**Détection YOLO** : ⚠️ résultats en dessous des attentes, principalement à cause de :
- La diversité des types de mauvaises herbes présents dans le dataset, insuffisamment représentés
- Un dataset de taille limitée (~600 images) au regard de cette diversité

**Pistes d'amélioration identifiées :**
- Augmenter la taille du dataset et équilibrer les classes par type de mauvaise herbe
- Techniques de data augmentation pour compenser la diversité limitée
- Explorer des outils dédiés à la génération d'environnements agricoles réalistes (ex: plugins Gazebo spécialisés, ou alternatives comme Unity/Unreal avec ROS bridge) pour débloquer l'intégration terrain

## 📁 Structure du dépôt

```
├── cad/                        # Fichiers SolidWorks (pièces + assemblage)
├── urdf/
│   ├── v-.urdf                 # Modèle robot exporté (liens, joints)
│   └── v-.csv                  # Données d'inertie
├── launch/
│   ├── gazebo.launch           # Lancement du robot dans Gazebo
│   └── display.launch          # Visualisation RViz
├── meshes/                     # Géométries 3D (châssis + 4 roues)
├── config/
│   └── joint_names_v-.yaml     # Configuration des joints
├── yolo_camera_ros.py          # Nœud ROS : détection YOLO en temps réel sur la caméra simulée
├── package.xml
├── CMakeLists.txt
└── README.md
```

## 📌 État du projet

🔄 En cours — Projet académique réalisé durant le Master (2ème année)
Simulation robotique fonctionnelle · Détection en cours d'amélioration · Environnement agricole à finaliser

## 👩‍💻 Auteure

**Sabrine Saidani**
Étudiante en Master Robotique Avancée & Intelligence Artificielle — ISET Bizerte
[LinkedIn](https://linkedin.com/in/sabrine-abdirahman-5712062a3)
