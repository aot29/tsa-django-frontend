#!/bin/bash

# pass the directory with the dumps to the script as first positional argument
for file in $1/*.sql
    do
      # taking advantage of the environment variables in the container. Note the single quotes.
      docker exec -i tsa-db-django-frontend /bin/bash -c 'mysql -u$MYSQL_USER -p$MYSQL_PASSWORD' < ${file}
      echo ${file}
      # views are not working, one file need changes!
    done

# apply data patch
docker exec -i tsa-db-django-frontend /bin/bash -c 'mysql -u$MYSQL_USER -p$MYSQL_PASSWORD' < setup/dbCorrections.sql
