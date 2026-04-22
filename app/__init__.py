from extensions import db, genHash, login_manager, migrate
from config import config_by_name
from flask import Flask
from app.auth.models import User, Role, Product, Client
from app.auth.utils.responses import ApiResponse

def create_app(config_name='dev'):
    app = Flask(__name__)
    
    # 1. Configuration
    app.config.from_object(config_by_name.get(config_name))
   
    # 2. Initialize Plugins

    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    login_manager.login_view = "auth.login_auth.login"

    @login_manager.unauthorized_handler
    def unauthorized():
        return ApiResponse(
            status="error",
            message="Full authentication is required to access this resource.",
            code=401
        ).to_json()
    
    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))   

    from app.auth.controllers.routes  import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')
    from app.employees.controllers.routes import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/employee')
    from app.products.controllers.routes import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/employee')

    #  Database Creation (Only for local dev)
    with app.app_context():
        db.create_all()
        # seed_data()
        print("---Database & Tables Initialized---")



    with app.app_context():
        print("\n--- MY REGISTERED ENDPOINTS ---")
        for rule in app.url_map.iter_rules():
            print(f"{rule.endpoint:30} {rule}")
        print("----------------------------------\n")

    return app

# def seed_data():

#     roles = ['admin', 'client', 'employee']
#     for r in roles:
#         if not Role.query.filter_by(name=r).first():
#             db.session.add(Role(name=r))

#     db.session.commit()
   
#     admin_role = Role.query.filter_by(name='admin').first()
#     if not User.query.filter(User.role.has(name='admin')).first():
#             admin_user = User(
#                  first_name='Kelvin',
#                 last_name='Kamau',
#                 username='Voke',
#                 email='kelvin.kamau@gmail.com',
#                 password=genHash('kelvin123'),
#                 role=admin_role
#             )
#             db.session.add(admin_user)
#             try:
#                 db.session.commit()
#                 print(" Admin user 'Voke' created:")
#             except Exception as e:
#                 db.session.rollback()
#                 print(f" Seeding Failed: {e}")
                
    