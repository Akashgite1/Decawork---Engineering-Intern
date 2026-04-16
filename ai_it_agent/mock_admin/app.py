from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'super_secret_mock_key'

# In-memory database
db = {
    "users": {
        "john@company.com": {
            "email": "john@company.com",
            "name": "John Doe",
            "password": "old_password_123",
            "license": "Basic",
            "status": "Active"
        }
    }
}

@app.route('/')
def index():
    return render_template('index.html', stats={"total_users": len(db["users"])})

@app.route('/users')
def list_users():
    return render_template('users.html', users=db["users"].values())

@app.route('/users/create', methods=['GET', 'POST'])
def create_user():
    if request.method == 'POST':
        email = request.form.get('email')
        name = request.form.get('name')
        password = request.form.get('password')
        license_type = request.form.get('license', 'None')
        
        if email in db['users']:
            flash(f"User {email} already exists!", 'danger')
            return redirect(url_for('list_users'))

        db['users'][email] = {
            "email": email,
            "name": name,
            "password": password,
            "license": license_type,
            "status": "Active"
        }
        flash(f"User {email} created successfully.", 'success')
        return redirect(url_for('list_users'))

    return render_template('create_user.html')

@app.route('/users/<path:email>/edit', methods=['GET', 'POST'])
def edit_user(email):
    user = db['users'].get(email)
    if not user:
        flash(f"User {email} not found.", 'danger')
        return redirect(url_for('list_users'))

    if request.method == 'POST':
        # Check which form was submitted or just get all fields
        new_password = request.form.get('password')
        new_license = request.form.get('license')

        if new_password:
            user['password'] = new_password
            flash(f"Password reset for {email}.", 'success')
        
        if new_license:
            user['license'] = new_license
            flash(f"License {new_license} assigned to {email}.", 'success')

        return redirect(url_for('list_users'))

    return render_template('edit_user.html', user=user)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
