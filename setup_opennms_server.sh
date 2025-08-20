#!/usr/bin/env bash

set -x
set -e
set -u
set -o pipefail

./compile.pl -DskipTests
./assemble.pl -p dir -DskipTests
export ONMS_RELEASE=$(./.circleci/scripts/pom2version.sh pom.xml)
echo "RUNAS=$(id -u -n)" > "target/opennms-${ONMS_RELEASE}/etc/opennms.conf"
docker run -d -e POSTGRES_HOST_AUTH_METHOD=trust -p 5432:5432 postgres:11
sleep 10
./target/opennms-"${ONMS_RELEASE}"/bin/runjava -s
sudo ./target/opennms-"${ONMS_RELEASE}"/bin/install -dis
./target/opennms-"${ONMS_RELEASE}"/bin/opennms -f start