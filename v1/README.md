## Setup Instructions

1. **Install dependencies:**

```bash
pip install -r requirements.txt
```

2. **Initialize the database:**

```bash
python init_db.py
```

3. **Start the Flask server:**

```bash
python app.py
```

4. **Open the frontend example in your browser**

## Key SQLAlchemy Features Demonstrated

1. **ORM Models**: Clean Python classes instead of raw SQL
2. **Relationships**: Easy one-to-many relationships between User and Post
3. **Type Safety**: SQLAlchemy provides type checking
4. **Query Interface**: Pythonic way to query the database
5. **Session Management**: Automatic transaction handling
6. **Serialization**: Custom `to_dict()` methods for JSON conversion

## Enhanced Features in this Version

1. **DELETE operations** for both users and posts
2. **Search functionality** for users and posts
3. **Better error handling** with proper status codes
4. **Input validation** and duplicate checking
5. **Cascading deletes** (when a user is deleted, their posts are too)
6. **More comprehensive frontend** with all CRUD operations

This SQLAlchemy version provides a more maintainable and scalable foundation while being perfect for learning modern backend development patterns.
