FROM python:3.10

# install some utils
RUN apt-get update && \
apt install -y --force-yes less nano lame ffmpeg

# install Python packages
RUN \
/usr/local/bin/python3.10 -m pip install --upgrade pip setuptools wheel && \
pip3 install django && \
pip3 install djangorestframework && \
pip3 install markdown && \
pip3 install mysqlclient && \
pip3 install simplekml && \
pip3 install geojson && \
pip3 install requests


COPY ./src /src
RUN mkdir -p /var/apache/tierstimmenarchiv.de/html/recordings