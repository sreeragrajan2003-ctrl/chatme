from flask import Flask, render_template, request, redirect, url_for, session, flash
from datetime import timedelta
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "hello"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.sqlite3'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.permanent_session_lifetime = timedelta(minutes=5)
db = SQLAlchemy(app)


# User model
class Users(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))

    def __init__(self, name, email, password):
        self.name = name
        self.email = email
        self.password = password


# Registration route
@app.route('/', methods=["GET", "POST"])
@app.route('/register', methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["nm"]
        email = request.form["email"]
        password = request.form["password"]
        repeat_password = request.form["repeat_password"]

        if password != repeat_password:
            flash("Passwords do not match!", "danger")
            return redirect(url_for('register'))

        # Check if email already exists
        existing_user = Users.query.filter_by(email=email).first()
        if existing_user:
            flash("Email already registered!", "warning")
            return redirect(url_for('register'))

        # Save user to database
        new_user = Users(name, email, password)
        db.session.add(new_user)
        db.session.commit()
        flash("Registration successful! Please login.", "success")
        return redirect(url_for('login'))

    return render_template("register.html")



@app.route('/login',methods=['POST','GET'])
def login():
    if request.method =='POST':
        email = request.form["email"]
        password = request.form["password"]
        existing_user = Users.query.filter_by(email=email).first()
        
        if not existing_user:
            flash("Mail id wrong !", "warning")
            return redirect(url_for('login'))
        else:
            if existing_user:
                if existing_user.password == password:
                    session["user"] = existing_user.name
                    flash("Login successful!", "success")
                    return redirect(url_for('home'))
                else:
        
                    flash("Incorrect password!", "danger")
        
    return render_template('login.html')


@app.route('/home')
def home():
    existing_user=session.get("user")
    users=Users.query.filter(Users.name != existing_user).all()
    return render_template('home.html',users=users)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
