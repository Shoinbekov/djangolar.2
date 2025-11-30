#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
from decouple import config  # ✅ добавляем импорт для .env


def main():
    """Run administrative tasks."""

    # ✅ читаем DJANGORLAR_ENV_ID из .env (по умолчанию — local)
    env_id = config('DJANGORLAR_ENV_ID', default='local')

    # ✅ указываем Django, какие настройки использовать
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', f'src.settings.{env_id}')

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
