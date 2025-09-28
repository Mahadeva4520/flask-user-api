from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory "database"
users = []

# Home route
@app.route('/')
def home():
    return jsonify({"message": "Welcome to the User API"}), 200

# GET all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

# POST (create a new user)
@app.route('/users', methods=['POST'])
def add_user():
    data = request.json
    users.append(data)
    return jsonify({"message": "User added successfully!", "user": data}), 201

# PUT (update a user by index)
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if 0 <= user_id < len(users):
        users[user_id] = request.json
        return jsonify({"message": "User updated successfully!", "user": users[user_id]}), 200
    return jsonify({"error": "User not found"}), 404

# DELETE (remove a user by index)
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if 0 <= user_id < len(users):
        deleted_user = users.pop(user_id)
        return jsonify({"message": "User deleted successfully!", "user": deleted_user}), 200
    return jsonify({"error": "User not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)
