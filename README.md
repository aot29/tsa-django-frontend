# Tsa API

Tierstimmenarchiv search interface and REST API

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
```

Build the image
`docker build -t tsa-django-frontend .`

Start he containers (including the database for testing)
`docker compose up -d`

Django should now be accessible at http://localhost:8000

### The first time: load test data
Open a mysql client as root on the container:
`docker exec -it tsa-db-django-frontend mysql -uroot -p` (the password is in .env)

Grant the user the required privileges (at the mysql prompt)
`GRANT SELECT, INSERT, UPDATE, DELETE, CREATE, DROP, INDEX, ALTER, LOCK TABLES ON *.* TO 'tsa_admin'@'%';`
Exit the container.

Get a database dump and import it: execute the following command on the host. 
This will use an extra volume for testing:
`setup/dbDumpImport.sh path-to-extracted-dump-dir`

## Try it out

http://localhost:8000/search/showdetails.json?unique_id=TSA:Accipiter_gentilis_CoMC_28_3_1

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

Now back on the host, correct the access permissions (if necessary)
`sudo chown -R $USER src`

Restart the containers.
Django should be accessible at http://localhost:8000

## Docs
See [Wiki](https://code.naturkundemuseum.berlin/Alvaro.Ortiz/tsa_API/-/wikis/home) for documentation