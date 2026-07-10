from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)  # Create the Flask app
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
db=SQLAlchemy(app)



class Todo(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)  

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/postmethod', methods=['POST'])
def postmethod():
    gottenwords = request.get_json()
    text = gottenwords.get("text", "")
    first_word = text.split()[0] if text else ""
    return jsonify({"word": first_word})  # <-- returns valid JSON
if __name__ == "__main__":
    app.run(debug=True)