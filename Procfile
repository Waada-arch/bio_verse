web: cd bio && python manage.py collectstatic --noinput && python manage.py migrate --noinput && gunicorn bio.wsgi:application --bind 0.0.0.0:$PORT
