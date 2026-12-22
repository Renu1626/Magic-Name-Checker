import os
import sys

def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'NameGenderApp.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError("Django install avvaledu") from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()