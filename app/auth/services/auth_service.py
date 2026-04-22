from app.auth.models.repo.user_repo import UserRepo as UserRepository
from app.auth.models.user import User
from app.auth.models.role import Role
from app.auth.models.client import Client
from extensions import db, genHash 
from werkzeug.security import check_password_hash
from flask_login import login_user 


class AuthService:
    @staticmethod
    def register_user(data):
        # 1. Validation: Check for existing user
        if UserRepository.get_by_email_or_username(data.get('email')) or \
              UserRepository.get_by_email_or_username(data.get('username')):
            return {"success": False, "message": "Email or username already in use", "code": 400}

        role_name = data.get('role', 'client').lower()
        target_role = Role.query.filter_by(name=role_name).first()

        if not target_role:
            return {"success": False, "message": f"Role '{role_name}' does not exist!", "code": 400}

        # 2. OOP instantiation: Create a new User object
        # We enforce lowercase roles for consistency (admin, user, guest)
        new_user = User(
            first_name=data.get('first_name'),
            last_name=data.get('last_name'),
            username=data.get('username'),
            email=data.get('email'),
            password=genHash(data.get('password')),
            role=target_role  # Assign the found role object
        )
        try:
            db.session.add(new_user)
            db.session.flush()


            if target_role.name == 'client':
                new_client = Client(user_id =new_user.id)
                db.session.add(new_client)
                
            db.session.commit()

       
        except Exception as e:
            db.session.rollback()
            return {"success": False, "message": f"Database error: {str(e)}", "code": 500}


        # 3. Persistence: Hand off the object to the Repo
        UserRepository.create_user(new_user)
        return {"success": True,"message": "User registered successfully!", "code": 201}

    @staticmethod
    def validate_login(entry, password):
        if not entry or not password:
            return {"success": False, "message": "Missing credentials", "code": 400}

        user = UserRepository.get_by_email_or_username(entry)
        
        if user and check_password_hash(user.password, password):
            login_user(user)# This is a Flask-Login function to log the user in
            # We return the User object so the Controller can access its attributes
            return {"success": True, "user": user, "code": 200}
            
        return {"success": False, "message": "Invalid credentials", "code": 401}