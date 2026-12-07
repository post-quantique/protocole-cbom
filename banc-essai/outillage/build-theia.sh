#!/bin/bash
set -e
mkdir -p "$(dirname "$0")/../.tools" && cd "$(dirname "$0")/../.tools"
export GOTOOLCHAIN=local GOPATH=$PWD/gopath GOCACHE=$PWD/gocache GOMODCACHE=$PWD/gopath/pkg/mod HOME=$PWD
[ -d cbomkit-theia ] || git clone -q --depth 1 --branch v1.1.2 https://github.com/cbomkit/cbomkit-theia.git
cd cbomkit-theia && git log -1 --format='%H %cd' && ../go/go/bin/go version && ../go/go/bin/go build -o ../cbomkit-theia-bin . && echo BUILD-OK
