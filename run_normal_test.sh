#!/usr/bin/env bash

set -x
set -e
set -u
set -o pipefail

export ONMS_RELEASE=$(./.circleci/scripts/pom2version.sh pom.xml)

./target/opennms-"${ONMS_RELEASE}"/bin/opennms stop
./target/opennms-"${ONMS_RELEASE}"/bin/opennms start
sleep 10
cd smoke-test
mvn -DskipITs=false integration-test -Dit.test=QuickAddNodeIT\#testQuickAddNode -Dorg.opennms.dev.container.host=host.docker.internal
cd ..
./target/opennms-"${ONMS_RELEASE}"/bin/opennms stop