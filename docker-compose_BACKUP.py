version: '3.4'

x-common-variables: &tsa_variables
  MYSQL_SERVER: ${DB_SERVER}
  MYSQL_DATABASE: ${DB_DATABASE}
  MYSQL_USER_DATABASE: ${DB_USER_DATABASE}
  MYSQL_USER: ${DB_USER}
  MYSQL_PASSWORD: ${DB_USER_PASS}
  MARIADB_USER: ${DB_USER}
  MARIADB_PASSWORD: ${DB_USER_PASS}
  MARIADB_ROOT_PASSWORD: ${DB_USER_PASS}
  HOST: ${HOST}
  SHORTS: ${SHORTS}

services:

  tsa-proxy:
    image: docker-registry.naturkundemuseum.berlin/tsa/tsa-pound:latest
    container_name: "tsa-proxy"
    ports:
      - "8899:80"
      - "443:443"
    volumes:
      - "./setup/pound.cfg:/etc/pound.cfg"
    restart: "${RESTART:-unless-stopped}"
    links:
      - tsa-frontend
      - tsa-input
    environment:
      - HOST=${HOST}

  frontend:
    image: "docker-registry.naturkundemuseum.berlin/tsa/tsa-django-frontend"
    container_name: "tsa-django-frontend"
    ports:
      - "8000:8000"
    volumes:
      - "./src:/src"
      - "${SHORTS}:/var/apache/tierstimmenarchiv.de/html/recordings"
      - "${WAVDATA}:/wavdata"
      - "./cache:/cache"
      - "./tests:/tests"
    links:
      - db
    depends_on:
      - db
    restart: "${RESTART:-unless-stopped}"
    environment:
      <<: *tsa_variables
    tty: true
    entrypoint: /bin/bash ./src/entrypoint.sh

  db:
    image: "mariadb:10.8"
    container_name: "tsa-db-django-frontend"
    restart: "${RESTART:-unless-stopped}"
    volumes:
      - tsa-mysql-data-api:/var/lib/mysql
    environment:
      <<: *tsa_variables

  tsa-input:
    image: docker-registry.naturkundemuseum.berlin/tsa/tsa-input:latest
    container_name: "tsa-input"
    volumes:
      - "${USER_CONTENT}:/UserContent"
      - "${AUDIO_PLUGIN_RESOURCES}:/Audio_Plugin_Resources"
      - "${AUDIO_PLUGIN_RESOURCES}:/var/www/html/Audio_Plugin_Resources:ro"
      - "${PATCH}/php.ini:/usr/local/lib/php.ini"
    restart: "${RESTART:-unless-stopped}"
    environment:
      <<: *tsa_variables

  tsa-spectrograms:
    image: docker-registry.naturkundemuseum.berlin/tsa/tsa-spectrograms:latest
    restart: "${RESTART:-unless-stopped}"
    container_name: "tsa-spectrograms"
    volumes:
      - "${AUDIO_PLUGIN_RESOURCES}:/Audio_Plugin_Resources"
      - "${USER_CONTENT}:/UserContent"
    tty: true
    entrypoint: /bin/bash /src/entrypoint.sh

volumes:
  tsa-mysql-data-api:
