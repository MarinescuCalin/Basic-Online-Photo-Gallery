from flask import Flask, request, render_template, redirect, url_for, flash, session, jsonify, send_from_directory
import os
from werkzeug.utils import secure_filename
from PIL import Image
import shutil

app = Flask(__name__)
app.secret_key = "secret"
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif'}
app.config['THUMBNAIL_FOLDER'] = 'static/thumbnails'

ALLOWED_USERS = {
    "admin": "admin123",
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def create_thumbnail(image_path, thumbnail_path):
    with Image.open(image_path) as img:
        img.thumbnail((200, 200))
        img.save(thumbnail_path)

@app.route('/image/<path:image_path>')
def image_page(image_path):
    image_url = url_for('static', filename=image_path)
    return render_template('image_page.html', image_url=image_url)

@app.route('/')
def index():
    gallery = {}
    for root, dirs, files in os.walk(app.config['UPLOAD_FOLDER']):
        for file in files:
            if allowed_file(file):
                category = os.path.basename(root)
                if category not in gallery:
                    gallery[category] = []
                gallery[category].append(file)
    return render_template('index.html', gallery=gallery)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in ALLOWED_USERS and ALLOWED_USERS[username] == password:
            session['username'] = username
            flash('Login successful!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid credentials, please try again.', 'error')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    flash('You have been logged out.')
    return redirect(url_for('index'))

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        if 'image' not in request.files:
            return jsonify({"error": "No image part"}), 400
        file = request.files['image']
        if file.filename == '':
            return jsonify({"error": "No selected file"}), 400
        if file and allowed_file(file.filename):
            name = request.form.get('name', file.filename)
            category = request.form.get('category', 'default')
            # Ensure the name is safe for a file system path
            safe_name = secure_filename(name)
            safe_category = secure_filename(category)
            upload_dir = os.path.join(app.config['UPLOAD_FOLDER'], safe_category)
            thumbnail_dir = os.path.join(app.config['THUMBNAIL_FOLDER'], safe_category)
            os.makedirs(upload_dir, exist_ok=True)
            os.makedirs(thumbnail_dir, exist_ok=True)

            # Get the file extension and construct the full path
            ext = file.filename.rsplit('.', 1)[1].lower()
            image_path = os.path.join(upload_dir, f"{safe_name}.{ext}")
            thumbnail_path = os.path.join(thumbnail_dir, f"{safe_name}.{ext}")

            file.save(image_path)
            create_thumbnail(image_path, thumbnail_path)
            return redirect(url_for('index'))
    return render_template('upload.html')

@app.route('/delete_gallery', methods=['POST'])
def delete_gallery():
    if 'username' in session and session['username'] == 'admin':
        category = request.form.get('category')
        if category:
            # Delete the entire directory associated with the gallery
            gallery_path = os.path.join(app.config['UPLOAD_FOLDER'], category)
            if os.path.exists(gallery_path):
                # Delete photos
                shutil.rmtree(gallery_path)
                
                # Delete thumbnails
                thumbnail_path = os.path.join(app.config['THUMBNAIL_FOLDER'], category)
                if os.path.exists(thumbnail_path):
                    shutil.rmtree(thumbnail_path)
                
                flash('Gallery deleted successfully!', 'success')
            else:
                flash('Gallery not found!', 'error')
        else:
            flash('Invalid request!', 'error')
    else:
        flash('Unauthorized access!', 'error')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)