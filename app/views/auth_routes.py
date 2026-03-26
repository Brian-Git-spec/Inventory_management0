from flask import Blueprint, request, render_template, abort
from app.presenters.auth_presenter import AuthPresenter
from flask_login import  current_user, login_required


auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    # 1. Capture the Input
    if request.method == 'POST':
        # 'request.form' is a dictionary containing all the user input
        user_data = request.form 
        
        # 2. Pass the Input to the Presenter
        result = AuthPresenter.register_user(user_data)
        
        return result["message"]

    # If GET, just show the input form
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # 1. Capture the Input
        entry = request.form.get('login_section')  # Can be username or email
        password = request.form.get('password')

        # 2. Pass the Input to the Presenter
        result = AuthPresenter.login_user(entry, password)
        
        if result["success"]:
            return f"Login succesfully {result['user'].username}!"
    # If GET, just show the input form
        return result["message"], 401

    return render_template('login.html')

@auth_bp.route('/')
def index():
    return "Welcome! Go to <a href='/register'>Register</a> or <a href='/login'>Login</a>"

@auth_bp.route('/admin/dashboard')
@login_required
def admin_dashboard():
    # Only allow if the 'role' column is 'admin'
    if not current_user.is_admin():
        abort(403) # Forbidden
    return "Welcome to the Admin Panel!"

@auth_bp.route('/employee/tasks')
@login_required
def employee_tasks():
    if not current_user.is_employee() and not current_user.is_admin():
        abort(403)
    return "Here are the inventory tasks."