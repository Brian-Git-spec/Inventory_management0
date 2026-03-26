from app import create_app, db
from app.models.user import User
from flask_login import LoginManager

# Initialize the factory
app = create_app()

# Initialize Login Manager
login_manager = LoginManager(app)
login_manager.login_view = 'auth.login'

@login_manager.user_loader
def load_user(user_id):
    # Carries the session ID to find the user in the database
    return User.query.get(int(user_id))

if __name__ == '__main__':
    with app.app_context():
        # This line triggers the User model to create the actual database file
        db.create_all() 
        print("Success: User Model synced with database.")
        
    app.run(debug=True)