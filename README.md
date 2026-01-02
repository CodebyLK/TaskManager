---
date: 2025-02-03 08:51:31
layout: post
---

# Task Tracker Flask App
## Project Description

This is a simple Task Manager application built with Flask. The application allows users to create, view, and manage tasks. Each task includes a title and a creation date in UTC Time.  

## Table of Contents

* Project Description
* Features
* Prerequisites
* Installation
* Usage
* Project Structure

## Features

* **Task Creation:** Add new tasks with a description and creation date.  
* **View Tasks:** View a list of all tasks.  
* **Edit Tasks:** Update the details of existing tasks.  
* **Delete Tasks:** Remove tasks from the task list.  
* Flask-SQLAlchemy for database management  
* Timezone handling for timestamp accuracy.  

## Prerequisites

* Python 3.7 or higher
* Flask  
* Flask-SQLAlchemy  

#  Installation 

1. Clone the Repository  
* git clone https://github.com/yourusername/task-manager-flask-app.git    **<font color="red"><b>not the actual repo. Needs to be changed</font></b>**
* cd task-manager-flask-app  

2. Create Virtual Environment
* python -m venv env

3. Activate the Virtual Environment:  
    * On Windows  
    .\env\Scripts\activate

    * On macOS/Linux  
    source env/bin/activate

4. Install Dependencies
    * pip install -r requirements.txt

## Usage

1. Set Environment Variables
    * Create a .env file in the root directory and add the following:  
    FLASK_APP=app
    FLASK_ENV=development

2. Initialize the Database:  
    flask shell  
    > from app import db  
    > db.create_all()  
    > exit()  

3. Run the Application:  
    flask run

4. Access the Application: Open your browser and go to http://127.0.0.1:5000.

## Project Structure

task-manager-flask-app/
|
|-app.py
|-models.py
|-forms.py
|-routes.py
|-data.db
|-.env
|-templates/
     |-index.html
     |-add.html
     |-edit.html
     |-delete.html
     |-base.html

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository.

2. Create a new branch (git checkout -b feature-branch).

3. Make your changes and commit (git commit -m 'Add some feature').

4. Push to the branch (git push origin feature-branch).

5. Open a pull request.

## License

This project is licensed under the MIT License. See the LICENSE file for more information.

## Acknowledgements

* Flask Documentation: https://flask.palletsprojects.com/  
* Flask-SQLAlchemy Documentation: https://flask-sqlalchemy.palletsprojects.com/  





