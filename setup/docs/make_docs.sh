#!/bin/bash

# 1. time only, the edit setup/docs/Doxyfile
# docker run --user $(id -u):$(id -g) -it --rm -v ${PWD}/setup:/setup greenbone/doxygen doxygen -g /setup/docs/Doxyfile

docker run --user $(id -u):$(id -g) -it --rm -v ${PWD}/setup:/setup -v ${PWD}/src:/src greenbone/doxygen doxygen /setup/docs/Doxyfile