import tkinter as tk
from tkinter import messagebox, simpledialog
import auth
import inventory
import sales
import reports

class SupermarketApp:
    def __init__(self, root):
        self.root = root
        self.root.title('Supermarket Management System')
        self.user_role = None
        self.username = None
        self.login_screen()

    def login_screen(self):
        self.clear_screen()
        from flask import Flask, render_template, request, redirect, url_for, session, flash
        import auth
        import inventory
        import sales
        import reports

        app = Flask(__name__)
        app.secret_key = 'supermarket_secret_key'  # Change this in production

        @app.route('/')
        def home():
            if 'username' in session:
                return render_template('dashboard.html', username=session['username'], role=session['role'])
            return redirect(url_for('login'))

        @app.route('/login', methods=['GET', 'POST'])
        def login():
            if request.method == 'POST':
                username = request.form['username']
                password = request.form['password']
                role = auth.authenticate_user(username, password)
                if role:
                    session['username'] = username
                    session['role'] = role
                    return redirect(url_for('home'))
                else:
                    flash('Invalid credentials')
            return render_template('login.html')

        @app.route('/logout')
        def logout():
            session.clear()
            return redirect(url_for('login'))

        if __name__ == '__main__':
            app.run(debug=True)
