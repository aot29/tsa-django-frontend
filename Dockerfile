FROM python:3.10

# install some utils
RUN apt-get update && \
apt install -y --force-yes less nano lame ffmpeg apache2 libapache2-mod-wsgi-py3

# install Python packages
COPY requirements.txt ./
RUN \
/usr/local/bin/python3.10 -m pip install --upgrade pip setuptools wheel && \
pip3 install django && \
pip3 install --no-cache-dir -r requirements.txt

COPY ./src /src
RUN mkdir -p /var/apache/tierstimmenarchiv.de/html/recordings
