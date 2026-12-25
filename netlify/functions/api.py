import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DJANGO_ROOT = PROJECT_ROOT / "bio"
sys.path.insert(0, str(DJANGO_ROOT))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bio.settings")
os.environ.setdefault("NETLIFY", "true")

import django

django.setup()

from django.core.management import call_command
from django.core.asgi import get_asgi_application
from mangum import Mangum

call_command("migrate", interactive=False, verbosity=0)

_mangum_handler = Mangum(get_asgi_application(), lifespan="off")


def handler(event, context):
    return _mangum_handler(event, context)
