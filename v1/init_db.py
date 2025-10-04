from app import app, db
from models import User, Post

def initialize_database():
    with app.app_context():
        # Create all tables
        db.create_all()

        # Check if sample data already exists
        if User.query.first() is None:
            # Create sample users
            user1 = User(name='John Doe', email='john@example.com')
            user2 = User(name='Jane Smith', email='jane@example.com')
            user3 = User(name='Bob Johnson', email='bob@example.com')

            db.session.add_all([user1, user2, user3])
            db.session.commit()

            # Create sample posts
            post1 = Post(
                title='First Post',
                content='This is the content of the first post',
                user_id=user1.id
            )
            post2 = Post(
                title='Second Post',
                content='This is the content of the second post',
                user_id=user2.id
            )
            post3 = Post(
                title='Third Post',
                content='This is another interesting post',
                user_id=user1.id
            )
            post4 = Post(
                title='Welcome to Flask',
                content='Learning Flask and SQLAlchemy is fun!',
                user_id=user3.id
            )

            db.session.add_all([post1, post2, post3, post4])
            db.session.commit()

            print("Database initialized with sample data!")
        else:
            print("Database already contains data!")

if __name__ == '__main__':
    initialize_database()