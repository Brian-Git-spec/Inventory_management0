# Flask Auth & Employee Management System
A robust Flask REST API featuring nested blueprints, role-based access control (RBAC), and a clean Service-Repository pattern.

## Features
1. Nested Blueprints: Organized route structure (/auth and /employee).
2. Hybrid Auth: Uses Flask-Login sessions with optional JSON re-verification for high-security endpoints.
3. Role-Based Security: Custom decorators to restrict access to admin, employee, or client.
4. Database Schema:
- Users & Roles (Authentication)
- Clients (One-to-One User Profiles)
- Products (Inventory management)

## Project Structure

text
.
├── app/
│   ├── auth/              # Core Auth logic (Login, Register)
│   ├── employees/         # Employee & Admin Dashboards
│   ├── products/          # Product Management
│   │   ├── repo/          # SQL Alchemy Queries
│   │   ├── services/      # Business Logic
│   │   └── controllers/   # API Endpoints
│   └── utils/             # Responses, Validators, Decorators
├── instance/              # SQLite Database (app.db)
├── run.py                 # Application Entry Point
└── config.py              # Environment Configurations

## Setup & Installation
### Clone and Enter
bash
git clone <>
cd Auth_system

### Virtual Environment
bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

### Initialize Database
The app is configured to auto-create and seed the database on the first run.
bash
python3 run.py

## API Endpoints
### Authentication
Method	Endpoint	    Description
POST	/auth/register	Register a new user (admin/client/employee)
POST	/auth/login	    Login and receive session cookie
POST	/auth/logout	Clear session cookie

### Management
Method	    Endpoint	                Access	    Description
GET	        /employee/admin/dashboard	Admin  	    High-security dashboard
GET	        /employee/<id>	            Logged In	Get specific employee details
POST        /employee/products	        Admin	    Add new inventory item

## Testing in Postman
1. Login First: You must hit /auth/login to set the session cookie before accessing protected routes.
2. JSON Headers: Always set Content-Type: application/json.
3. Admin Dashboard: Requires username and password in the JSON body for re-verification.
