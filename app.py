from flask import Flask, request, jsonify, render_template
import os

app = Flask(__name__)

# Create uploads directory if it doesn't exist
if not os.path.exists("uploads"):
    os.makedirs("uploads")

# Function to register user (for demo purposes, prints to console)
def register_user(user_id, image_paths, name, bio):
    print(f"User ID: {user_id}")
    print(f"Name: {name}")
    print(f"Bio: {bio}")
    print(f"Images: {image_paths}")
    # Here you would add logic to save the user data to a database

# Route for displaying the registration form
@app.route('/register', methods=['GET'])
def register_form():
    return render_template('register.html')

# Route for registering a user
@app.route('/register', methods=['POST'])
def register():
    user_id = request.form.get("userId")
    name = request.form.get("name")
    bio = request.form.get("bio")
    images = request.files.getlist("images")
    image_paths = []

    # Save images locally
    for img in images:
        img_path = os.path.join("uploads", img.filename)
        img.save(img_path)
        image_paths.append(img_path)

    try:
        register_user(user_id, image_paths, name, bio)
        return jsonify({"message": "User registered successfully!"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)
