# OneLMS


## About

OneLMS is a project, originally developed by a single high school student that aims to make school assignment management across different learning management systems easier. The primary goal is to have a user be able to create an account, then link their different learning management system (LMS) accounts to their account, and then be able to view and organize all of their assignments in one place, with some other helpful features as well. **Currently still very much in development.**


## Setup (primarily for developers)

1. After cloning the repository, make sure the required packages are installed in a python virtual environment from the *requirements.txt* file:
```
$ cd <onelms-parent-dir-path>
$ python -m venv .venv
$ source ./.venv/bin/activate
$ pip install -r requirements.txt
```
2. Run Website:
    * For Developer Site (currently only one implemented):
        1. Run this from the `src/djangocode` subdirectory of the project:
        `python manage.py runserver`
        2. To access the server, go to http://localhost:8000/ on the computer where the server is running.
