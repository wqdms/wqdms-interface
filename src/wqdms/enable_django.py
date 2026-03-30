import os

os.environ["DJANGO_SETTINGS_MODULE"] = "interface.settings"
os.environ["DJANGO_ALLOW_ASYNC_UNSAFE"] = "true"
os.environ["PYTHONUNBUFFERED"] = "1"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"


def setup_django():
    import django

    django.setup()


if __name__ in ["__main__"]:
    setup_django()
