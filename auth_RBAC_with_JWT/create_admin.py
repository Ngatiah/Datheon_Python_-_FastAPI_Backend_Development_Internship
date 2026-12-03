
from database import SessionLocal
from models import User
from auth import get_password_hash

def create_admin():
    db = SessionLocal()

    try:
        username = input("Enter admin username: ")
        password = input("Enter admin password: ")

        existing_user = db.query(User).filter(
            User.username == username
        ).first()

        if existing_user:
            print("User already exists.")

            if existing_user.role == "admin":
                print("This user is already an admin.")
            else:
                print("Promoting existing user to admin...")
                existing_user.role = "admin"
                db.commit()
                print("User promoted successfully.")

            return

        admin = User(
            username=username,
            hashed_password=get_password_hash(password),
            role="admin"
        )

        db.add(admin)
        db.commit()

        print("Admin account created successfully.")

    finally:
        db.close()


if __name__ == "__main__":
    create_admin()
