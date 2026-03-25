from flask import Flask, render_template
from routes.auth_routes import auth_bp
from routes.trip_routes import trip_bp

app = Flask(__name__)
app.secret_key = "travel_secret"

# Homepage route
@app.route("/")
def home():
    return render_template("index.html")

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(trip_bp)

if __name__ == "__main__":
    app.run(debug=True)