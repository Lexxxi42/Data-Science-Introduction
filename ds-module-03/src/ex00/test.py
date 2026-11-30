#!/usr/bin/env python3
import os

if __name__ == '__main__':
    environment = os.environ.get('VIRTUAL_ENV')
    if environment:
        print(f'Virtual enviroment: {environment}')
    else:
        print('Virtual enviroment not active')

"""
Активация виртуального окружения: source joanegla/bin/activate
Дективация виртуального окружения: deactivate
"""