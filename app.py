from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user

app = Flask(__name__)
app.secret_key = 'misamigos12'  

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Diccionario para almacenar usuarios {id: User}
usuarios = {}
user_id_sequence = 1  # Para asignar IDs únicos

class User(UserMixin):
    def __init__(self, id, username, password):
        self.id = str(id)
        self.username = username
        self.password = password

@login_manager.user_loader
def load_user(user_id):
    return usuarios.get(user_id)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    global user_id_sequence
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if any(u.username == username for u in usuarios.values()):
            flash('El nombre de usuario ya existe. Elija otro.')
            return redirect(url_for('register'))
        
        user = User(user_id_sequence, username, password)
        usuarios[str(user_id_sequence)] = user
        user_id_sequence += 1

        flash('Usuario registrado correctamente. Por favor, inicie sesión.')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = next((u for u in usuarios.values() if u.username == username and u.password == password), None)

        if user:
            login_user(user)
            flash('Sesión iniciada correctamente.')
            return redirect(url_for('protected'))
        else:
            flash('Usuario o contraseña incorrectos.')
            return redirect(url_for('login'))
    return render_template('login.html')

@app.route('/protected')
@login_required
def protected():
    return f'Hola {current_user.username}, esta es una página protegida.'

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Sesión cerrada correctamente.')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
