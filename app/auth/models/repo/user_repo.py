
from app.auth.models.role import Role
from app.auth.models.user import User
from app import db
from flask_login import login_user as flask_login_user
from werkzeug.security import generate_password_hash, check_password_hash

class UserRepo:
    @staticmethod
    def get_by_email_or_username(identifier):
        return User.query.filter((User.username == identifier) | (User.email == identifier)).first()
    
    @staticmethod
    def create_user(user_obj):
        db.session.add(user_obj)
        db.session.commit()
        return user_obj


    @staticmethod
    def register_user(form_data):
        role_name = form_data.get('role', 'client').lower()
        role_obj = Role.query.filter_by(name=role_name).first()

        if not role_obj:
            return {"success": False, "message": f"Role as '{role_name}' does not exist!"}
        

        hashed_password = generate_password_hash(form_data.get('password'))
        # The 'form_data' carries the input from the View
        # We extract specific pieces to create a Model object
        new_user = User(
            first_name=form_data.get('first_name'),
            last_name=form_data.get('last_name'),
            username=form_data.get('username'),
            email=form_data.get('email'),
            password=hashed_password,
            role=role_obj
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        return {"success": True, "message": "Input received and User saved!"}
    @staticmethod
    def login_user_logic(entry, password):
        # 'entry' can be either username or email
        user = User.query.filter((User.username == entry) | (User.email == entry)).first()
        
        if user and check_password_hash(user.password, password):
            flask_login_user(user)  # This is a Flask-Login function to log the user in
            return {"success": True, "user": user}
        
        return {"success": False, "message": "Invalid credentials!"}