from extensions import db

class Client(db.Model):
    __tablename__ = 'clients'
    
    id = db.Column(db.Integer, primary_key=True)
    company_name = db.Column(db.String(100), nullable=True)
    phone = db.Column(db.String(20), nullable=True)


    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    user = db.relationship('User', back_populates='client_profile')

    def __repr__(self):
        return f"<Client Profile for User ID {self.user_id}>"