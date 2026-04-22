from app import create_app, db

# Initialize the factory
app = create_app('dev')

if __name__ == '__main__':
    with app.app_context():
        
        # This line triggers the User model to create the actual database file
        db.create_all() 
        print("Success: User Model synced with database.")
        
    app.run(debug=True)