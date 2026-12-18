
import getpass
from app import app, db, User
from werkzeug.security import generate_password_hash

with app.app_context():
    db.create_all()

    username = input("Enter admin username: ").strip()
    password = getpass.getpass("Enter admin password: ")

    if not username or not password:
        print("Username and password cannot be empty.")
    else:
        existing = User.query.filter_by(username=username).first()

        if existing:
            print("This username already exists.")
        else:
            admin = User(
                username=username,
                password=generate_password_hash(password),
                role="admin"
            )

            db.session.add(admin)
            db.session.commit()

            print("Admin created successfully.")
