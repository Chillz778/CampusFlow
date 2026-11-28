
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager


# Database connection manager
db = SQLAlchemy()

# Database migration manager
migrate = Migrate()

# User login/session manager
login_manager = LoginManager()
