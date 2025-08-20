#!/usr/bin/env bash

set -x
set -e
set -u
set -o pipefail

export ONMS_RELEASE=$(./.circleci/scripts/pom2version.sh pom.xml)

./target/opennms-"${ONMS_RELEASE}"/bin/opennms start
sleep 10
cd script-free-implementation
pipenv run gen
./target/opennms-"${ONMS_RELEASE}"/bin/opennms stop