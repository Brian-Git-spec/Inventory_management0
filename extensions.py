from werkzeug.security import generate_password_hash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate


genHash = generate_password_hash
db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()
