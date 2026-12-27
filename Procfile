web: gunicorn findthatcharity.wsgi:application --workers 2 --threads 4 --timeout 30 --max-requests 2000 --max-requests-jitter 200
release: sh ./release.sh