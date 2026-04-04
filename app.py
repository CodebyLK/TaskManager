import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flaskwebgui import FlaskUI

# 1. Initialize the Flask App
app = Flask(__name__)

# 2. Configuration
# This ensures your database is always created in the exact same folder as app.py
basedir = os.path.abspath(os.path.dirname(__file__))

app.config['SECRET_KEY'] = 'your_secret_key_here' # Required for WTForms and Flash messages
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(basedir, 'data.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# 3. Initialize the Database
db = SQLAlchemy(app)

# 4. Import Routes
# We import routes down here to prevent "circular import" errors,
# because routes.py needs to import 'app' and 'db' from this file first.
from routes import *

# 5. Run the Application
if __name__ == '__main__':

    # --- OPTION 1: Standard Web Server (Browser) ---
    # Use this if you want to test it normally at localhost:8000
    # app.run(debug=True, host='0.0.0.0', port=8000)

    # --- OPTION 2: Desktop App Mode ---
    # This opens your app in a standalone window, completely hiding the browser UI
    FlaskUI(app=app, server="flask", width=1000, height=800).run()