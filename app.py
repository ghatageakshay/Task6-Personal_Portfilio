from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from tinydb import TinyDB, Query
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # For flash messages

# Initialize TinyDB
db_path = 'messages.json'
db = TinyDB(db_path)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/contact", methods=['POST'])
def contact():
    try:
        # Get form data
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        
        # Validate that all fields are provided
        if not name or not email or not message:
            flash('Please fill in all fields.', 'error')
            return redirect(url_for('home') + '#contact')
        
        # Create message entry with timestamp
        message_data = {
            'name': name,
            'email': email,
            'message': message,
            'timestamp': datetime.now().isoformat()
        }
        
        # Insert into TinyDB
        db.insert(message_data)
        
        # Success message
        flash('Thank you for your message! I will get back to you soon.', 'success')
        return redirect(url_for('home') + '#contact')
        
    except Exception as e:
        flash('An error occurred. Please try again later.', 'error')
        return redirect(url_for('home') + '#contact')

if __name__ == "__main__":
    app.run(debug=True)