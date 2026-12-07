# Outillage du banc d'essai cbom.fr v0.1

Ces scripts recréent le cache `benchmark/.tools/` (non versionné, environ 1,5 Go) :

1. `./fetch.sh` : JDK 21, SonarQube Community Build 26.12.0.136340, sonar-scanner 8.5.0.16571,
   sonar-cryptography 1.6.1, Go 1.27.4, pqcscan 0.8.0, Semgrep (venv) ; JDK 25 à ajouter pour compiler le corpus Java.
2. `./build-theia.sh` : compile CBOMkit-theia v1.1.2.
3. `./start-sonar.sh` : lance SonarQube sur 127.0.0.1:9765. Créer ensuite, pour java, py et go, un profil
   qualité qui active la règle « Cryptographic Inventory (CBOM) » (sonar-java-crypto:Inventory, etc.) et le
   définir par défaut ; sans cette règle, aucun CBOM n'est produit.

Les commandes exactes de chaque exécution sont dans `../executions.json`.
