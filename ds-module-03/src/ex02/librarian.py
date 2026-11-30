#!/usr/bin/env python3
import os, subprocess, sys, shutil
import importlib.metadata

def is_instaled_library():
    return {package.metadata['Name'] for package in importlib.metadata.distributions()}

def make_archive(environment, zip_name, zip_type):
    shutil.make_archive(zip_name, zip_type, environment)

def create_library(libraries):
    with open('requirements.txt', 'w') as file:
        file.write('\n'.join(libraries))

def install():
    print('Installing...')
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt', '--quiet'], check=True)

def checkout_env(environment, name = 'joanegla'):
    if environment:
        name_of_env = os.path.basename(environment)
        if name_of_env == name: 
            return True
        else: raise RuntimeError(f'Invalid enviroment. You need {name}, but have {name_of_env}')
    else: raise RuntimeError('Virtual enviroment is not active or not exist. Check your virtual enviroment')

def save_installed_lib():
    subprocess.run([sys.executable, '-m', 'pip', 'list'])
    with open('requirements.txt', 'w') as f:
        subprocess.run([sys.executable, '-m', 'pip', 'freeze'], stdout=f)

def main():
    environment = os.environ.get('VIRTUAL_ENV')
    libraries = ["beautifulsoup4", "pytest"]
    zip_name = 'joanegla'
    zip_type = 'zip'
    zip_file = f'{zip_name}.{zip_type}'

    try:
        checkout_env(environment)

        installed_lib = is_instaled_library()
        library = [lib.split('==')[0].lower() for lib in installed_lib]

        non_installed = [lib for lib in libraries if lib.lower() not in library]

        if non_installed:
            print(f"Отсутствующие библиотеки: {', '.join(non_installed)}")
            create_library(non_installed)
            install()
        else:
            print(f'libraries is already install')

        save_installed_lib()

        if not os.path.exists(zip_file):
            print('Create archive...')
            make_archive(environment, zip_name, zip_type)

    except RuntimeError as e:
        print(e)
    
if __name__ == '__main__':
    main()
#which python3