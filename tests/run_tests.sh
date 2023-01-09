#!/bin/bash
export PYTHONPATH=$PYTHONPATH:/src:/src/api/tsa:/usr/local/lib/python3.10/site-packages:/usr/local/lib/python3.9/dist-packages && \
green -vvv /tests
