from flask import Flask, render_template, request
import os

app = Flask(__name__)

# Path to store uploads
UPLOAD_FOLDER = os.path.join("static", "uploads")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create folder if not exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route("/")
def home():
    return render_template("home.html")

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'evidence' not in request.files:
        return "No file selected"

    file = request.files['evidence']

    if file.filename == '':
        return "No file selected"

    upload_folder = os.path.join("static", "uploads")
    os.makedirs(upload_folder, exist_ok=True)

    save_path = os.path.join(upload_folder, file.filename)
    file.save(save_path)

    return f"File uploaded successfully: {file.filename}"

if __name__ == "__main__":
    app.run(debug=True)
