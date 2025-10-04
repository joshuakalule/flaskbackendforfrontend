from flask import Flask, jsonify, request
from flask_cors import CORS
from models import db, User, Post
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tutorial.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db.init_app(app)
CORS(app)

# Routes
@app.route('/')
def home():
    return jsonify({
        "message": "Welcome to the Flask SQLAlchemy API Tutorial!",
        "endpoints": {
            "users": {
                "GET": "/users",
                "POST": "/users",
                "GET by ID": "/users/<id>",
                "DELETE": "/users/<id>"
            },
            "posts": {
                "GET": "/posts",
                "POST": "/posts",
                "GET by ID": "/posts/<id>",
                "DELETE": "/posts/<id>"
            },
            "user_posts": "/users/<id>/posts"
        }
    })

# User routes
@app.route('/users', methods=['GET'])
def get_users():
    try:
        users = User.query.all()
        return jsonify([user.to_dict() for user in users])
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    try:
        user = User.query.get_or_404(user_id)
        return jsonify(user.to_dict())
    except Exception as e:
        return jsonify({"error": str(e)}), 404

@app.route('/users', methods=['POST'])
def create_user():
    try:
        data = request.get_json()

        if not data or 'name' not in data or 'email' not in data:
            return jsonify({"error": "Name and email are required"}), 400

        # Check if email already exists
        existing_user = User.query.filter_by(email=data['email']).first()
        if existing_user:
            return jsonify({"error": "Email already exists"}), 400

        user = User(
            name=data['name'],
            email=data['email']
        )

        db.session.add(user)
        db.session.commit()

        return jsonify(user.to_dict()), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    try:
        user = User.query.get_or_404(user_id)

        db.session.delete(user)
        db.session.commit()

        return jsonify({"message": "User deleted successfully"})

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

# Post routes
@app.route('/posts', methods=['GET'])
def get_posts():
    try:
        posts = Post.query.all()
        return jsonify([post.to_dict() for post in posts])
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/posts/<int:post_id>', methods=['GET'])
def get_post(post_id):
    try:
        post = Post.query.get_or_404(post_id)
        return jsonify(post.to_dict())
    except Exception as e:
        return jsonify({"error": str(e)}), 404

@app.route('/posts', methods=['POST'])
def create_post():
    try:
        data = request.get_json()

        if not data or 'title' not in data or 'content' not in data or 'user_id' not in data:
            return jsonify({"error": "Title, content, and user_id are required"}), 400

        # Check if user exists
        user = User.query.get(data['user_id'])
        if not user:
            return jsonify({"error": "User not found"}), 404

        post = Post(
            title=data['title'],
            content=data['content'],
            user_id=data['user_id']
        )

        db.session.add(post)
        db.session.commit()

        return jsonify(post.to_dict()), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route('/posts/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    try:
        post = Post.query.get_or_404(post_id)

        db.session.delete(post)
        db.session.commit()

        return jsonify({"message": "Post deleted successfully"})

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@app.route('/users/<int:user_id>/posts', methods=['GET'])
def get_user_posts(user_id):
    try:
        user = User.query.get_or_404(user_id)
        posts = Post.query.filter_by(user_id=user_id).all()
        return jsonify([post.to_dict() for post in posts])
    except Exception as e:
        return jsonify({"error": str(e)}), 404

# Search and filter routes
@app.route('/search/posts', methods=['GET'])
def search_posts():
    try:
        query = request.args.get('q', '')
        if not query:
            return jsonify({"error": "Query parameter 'q' is required"}), 400

        posts = Post.query.filter(
            (Post.title.ilike(f'%{query}%')) |
            (Post.content.ilike(f'%{query}%'))
        ).all()

        return jsonify([post.to_dict() for post in posts])

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/users/search', methods=['GET'])
def search_users():
    try:
        query = request.args.get('q', '')
        if not query:
            return jsonify({"error": "Query parameter 'q' is required"}), 400

        users = User.query.filter(
            (User.name.ilike(f'%{query}%')) |
            (User.email.ilike(f'%{query}%'))
        ).all()

        return jsonify([user.to_dict() for user in users])

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({"error": "Method not allowed"}), 405

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)