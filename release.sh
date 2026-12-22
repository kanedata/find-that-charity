python manage.py createcachetable
python manage.py migrate --database=data --noinput
python manage.py migrate --database=admin --noinput
python manage.py clearcache