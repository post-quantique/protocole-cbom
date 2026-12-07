#!/bin/bash
mkdir -p "$(dirname "$0")/../.tools" && cd "$(dirname "$0")/../.tools"
export JAVA_HOME=$PWD/jdk21/jdk-21.0.13.1+2 PATH=$PWD/jdk21/jdk-21.0.13.1+2/bin:$PATH
SQ=$PWD/sonarqube/sonarqube-26.12.0.136340
exec $SQ/bin/linux-x86-64/sonar.sh console
