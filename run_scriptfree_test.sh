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
pipenv run python3 test_script/opennms_exp/point_runner_to_latest.py
pipenv run python3 -m test_script.opennms_exp.quick_add_node_runner
cd ..
./target/opennms-"${ONMS_RELEASE}"/bin/opennms stop