Tierstimmenarchiv search interface and REST API

## Deployment
If the server is already running and all you need to do is upload some minor changes to the code, see
[Deploy-on-production-server](https://code.naturkundemuseum.berlin/db-devel/tsa/-/wikis/Deploy-on-production-server)

## Testing

Create a .env file with
```
# database server name
MYSQL_SERVER=tsa-db-django-frontend
# database user name
MYSQL_USER=tsa_admin
# database user password
MYSQL_USER_PASS=password-as-in-the-db-dump
# database name
MYSQL_DATABASE=tsa_data
# database root user
MYSQL_ROOT_USER_PASS=password-as-in-the-db-dump
# host
HOST=localhost
# Restart containers
RESTART=no
# MP3 shorts, accessible from the web
SHORTS=path-to-shorts-on-the-host
# main wav data, not accessible from the web
WAVDATA=path-to-wavdata-on-the-host
```

Build the image
`docker build -t tsa-django-frontend .`

Start the containers (including the database for testing)
`docker compose up -d`

Django should now be accessible at http://localhost:8000

### The first time: load test data
Open a mysql client as root on the container:
`docker exec -it tsa-db-django-frontend mysql -uroot -p` (the password is in .env)

Grant the user the required privileges (at the mysql prompt)
`GRANT SELECT, INSERT, UPDATE, DELETE, CREATE, DROP, INDEX, ALTER, LOCK TABLES ON *.* TO 'tsa_admin'@'%';`
Exit the container.

Get a database dump. Extract it. Import it by executing (on the host):
`setup/dbDumpImport.sh path-to-extracted-dump-dir-on-host`

The database patch in `setup/dbCorrections.sql` is applied during import.

## Try it out

Webinterface
http://localhost:8000/search/query.html

JSON API
http://localhost:8000/search/showdetails.json?unique_id=TSA:Accipiter_gentilis_CoMC_28_3_1

## Test
Call Docker compose to start the container for testing

`docker compose up -d`

This will mount the ./src, ./tests dirs (among others).

Run the tests:
`docker exec -ti tsa-django-frontend bash /tests/run_tests.sh`

## Deploy
The image contains a copy of the ./src and ./settings dirs,
so if you edited those, rebuild the image:
`docker build -t tsa-django-frontend .`

Login to Harbor in Docker:
* Open https://docker-registry.naturkundemuseum.berlin/
* Under your name, select profile
* Copy the OICD secret by clicking on the copy icon
On the command line, do

`docker login -u your.name docker-registry.naturkundemuseum.berlin`

When prompted for a password, paste the OICD secret.

Push the new image to MfN Harbour
```
docker tag tsa-django-frontend:latest docker-registry.naturkundemuseum.berlin/tsa/tsa-django-frontend:latest
docker push docker-registry.naturkundemuseum.berlin/tsa/tsa-django-frontend:latest
```

## Extra: re-create the Django app
The Django app is mounted by docker-compose from the directory ./src
in the Git repository.

__So normally, you won't have to do this. __

But if for some reason you have to re-create the app:

Open a CLI to the api container
`docker exec -it tsa-django-frontend /bin/bash`

Create the Django project, app and ORM
```
cd /src
django-admin startproject api
cd /src/api
python manage.py runserver 0.0.0.0:8000
```
Django should be accessible at localhost:8000

Edit /src/api/api/settings.py
```
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.getenv('MYSQL_DATABASE'),
        'USER': os.getenv('MYSQL_USER'),
        'PASSWORD': os.getenv('MYSQL_PASSWORD'),
        'HOST': os.getenv('MYSQL_SERVER'),
        'PORT': '3306',
    }
}
```

Create the database models
```
cd /src/api
python manage.py startapp search_api
python manage.py inspectdb > ./search_api/models.py
```
for the user tables
```
python manage.py inspectdb --database user > ./api/user_models.py
```

Now back on the host, correct the access permissions (if necessary)
`sudo chown -R $USER src`

Restart the containers.

Migrate the tables for the Django middlewares
`./manage.py migrate`

Django should be accessible at http://localhost:8000