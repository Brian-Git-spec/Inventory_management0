from app.models.user import User
from app import db
from flask_login import login_user

class AuthPresenter:
    @staticmethod
    def register_user(form_data):
        # The 'form_data' carries the input from the View
        # We extract specific pieces to create a Model object
        new_user = User(
            first_name=form_data.get('first_name'),
            last_name=form_data.get('last_name'),
            username=form_data.get('username'),
            email=form_data.get('email'),
            password=form_data.get('password'),
            role=form_data.get('role', 'client')
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        return {"success": True, "message": "Input received and User saved!"}
    @staticmethod
    def login_user(entry, password):
        # 'entry' can be either username or email
        user = User.query.filter((User.username == entry) | (User.email == entry)).first()
        
        if user and user.password == password:
            login_user(user)  # This is a Flask-Login function to log the user in
            return {"success": True, "user": user}
        
        return {"success": False, "message": "Invalid credentials!"}