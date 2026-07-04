from flask import Flask, request, jsonify
from models import db
from repository import UserRepository

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()

# ---------- Create User ----------
@app.route("/users", methods=["POST"])
def create_user():

    data = request.get_json()

    user = UserRepository.create(
        data["name"]
    )

    return jsonify({
        "id": user.id,
        "name": user.name
    })

# ---------- Get Users ----------
@app.route("/users")
def get_users():

    users = UserRepository.get_all()

    return jsonify([
        {
            "id": user.id,
            "name": user.name
        }
        for user in users
    ])

# ---------- Health ----------
@app.route("/health")
def health():

    return jsonify({
        "status": "healthy"
    })

if __name__ == "__main__":
    app.run(debug=True)
