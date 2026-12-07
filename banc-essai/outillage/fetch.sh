#!/bin/bash
# Télécharge l'outillage du benchmark (cache local, hors dist/).
set -u
mkdir -p "$(dirname "$0")/../.tools" && cd "$(dirname "$0")/../.tools"
dl(){ [ -s "$2" ] || curl -sSfL --retry 3 -o "$2" "$1" && echo "ok $2"; }
dl "https://github.com/adoptium/temurin21-binaries/releases/download/jdk-21.0.13.1%2B2/OpenJDK21U-jdk_x64_linux_hotspot_21.0.13.1_2.tar.gz" jdk21.tar.gz
dl "https://binaries.sonarsource.com/Distribution/sonarqube/sonarqube-26.12.0.136340.zip" sonarqube.zip
dl "https://binaries.sonarsource.com/Distribution/sonar-scanner-cli/sonar-scanner-cli-8.5.0.16571-linux-x64.zip" sonar-scanner.zip
dl "https://github.com/cbomkit/sonar-cryptography/releases/download/1.6.1/sonar-cryptography-plugin-1.6.1.jar" sonar-cryptography-plugin-1.6.1.jar
dl "https://go.dev/dl/go1.27.4.linux-amd64.tar.gz" go.tar.gz
dl "https://github.com/anvilsecure/pqcutils/releases/download/0.8.0/pqcscan-0.8.0-x86_64-unknown-linux-musl.tar.gz" pqcscan.tar.gz
echo "downloads done"
for f in jdk21.tar.gz go.tar.gz pqcscan.tar.gz; do d="${f%.tar.gz}"; [ -d "$d" ] || { mkdir -p "$d" && tar -xzf "$f" -C "$d"; }; done
for f in sonarqube.zip sonar-scanner.zip; do d="${f%.zip}"; [ -d "$d" ] || { mkdir -p "$d" && python3 -c "import zipfile,sys; zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])" "$f" "$d"; }; done
[ -d semgrep-venv ] || { python3 -m venv semgrep-venv && semgrep-venv/bin/pip install -q semgrep; }
semgrep-venv/bin/semgrep --version
echo "ALL DONE"
