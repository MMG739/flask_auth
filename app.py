from flask import Flask, render_template, redirect, url_for, request, session, flash
from flask_sqlalchemy import SQLAlchemy
from authlib.integrations.flask_client import OAuth
from api_key import CLIENT_ID, CLIENT_SECRET

app = Flask(__name__)
secret_key = 'your_secret_key'
app.secret_key = secret_key

#database setup webapp
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///webapp.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# OAuth setup
oauth = OAuth(app)
google = oauth.register(
    name='google',
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    client_kwargs={'scope': 'openid email profile'},
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration'
)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)

    def __repr__(self):
        return f'<User {self.username}>'


# Define a home route
@app.route('/')
def home():
    return "Welcome to the Flask Authentication App!"

# Define a login route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['login']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and user.password == password:
            session['username'] = username
            return redirect(url_for('dashboard'))
        else:
            # Show a friendly error and keep the form
            flash("Identifiants invalides. Vérifiez votre login et mot de passe.", "error")
            return render_template("login.html")
    return render_template("login.html")

# Register route
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['login']
        password = request.form['password']
        if User.query.filter_by(username=username).first():
            flash("Ce login existe déjà. Choisissez un autre identifiant.", "error")
            return render_template("login.html")
        new_user = User(username=username, password=password)
        db.session.add(new_user)
        db.session.commit()
        session['username'] = username
        return redirect(url_for('dashboard'))
    
    return render_template("login.html")

# Google login route
@app.route('/login/google')
def google_login():
    try:
        redirect_uri = url_for('google_authorize', _external=True)
        return google.authorize_redirect(redirect_uri)
    except Exception as e:
        flash("Erreur lors de la connexion avec Google. Veuillez réessayer.", "error")
        return redirect(url_for('login'))
# Google authorize route
@app.route('/authorize/google')
def google_authorize():
    token = google.authorize_access_token()
    userinfo_endpoint = google.server_metadata['userinfo_endpoint']
    resp = google.get(userinfo_endpoint)
    user_info = resp.json()
    username = user_info['email']

    user = User.query.filter_by(username=username).first()
    if not user:
        user = User(username=username, password='')  # No password for OAuth users
        db.session.add(user)
        db.session.commit()

    session['username'] = username
    session['OAuth_token'] = token
    return redirect(url_for('dashboard'))

#Define a logout route
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))


# Define a Dashboard route
@app.route('/dashboard')
def dashboard():
    return render_template("dashboard.html")

# Run the app
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)