export PYTHONPATH=$PYTHONPATH:/usr/local/lib/python3.10/site-packages:/usr/local/lib/python3.9/dist-packages && \
apache2ctl restart && \
if test -f "/src/api/manage.py"; then
   python3 /src/api/manage.py collectstatic --no-input
   python3 /src/api/manage.py runserver 0.0.0.0:8000 >> /tmp/logs.txt
fi
