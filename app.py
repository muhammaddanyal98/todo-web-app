from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


# DATABASE MODEL
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    done = db.Column(db.Boolean, default=False)


with app.app_context():
    db.create_all()


@app.route('/')
def index():
    search = request.args.get('search')

    if search:
        tasks = Task.query.filter(Task.name.contains(search)).all()
    else:
        tasks = Task.query.all()

    return render_template('index.html', tasks=tasks, search=search)


# ADD
@app.route('/add', methods=['POST'])
def add():
    name = request.form.get('task')
    if name:
        db.session.add(Task(name=name))
        db.session.commit()
    return redirect('/')


# DELETE
@app.route('/delete/<int:id>')
def delete(id):
    task = Task.query.get(id)
    if task:
        db.session.delete(task)
        db.session.commit()
    return redirect('/')


# TOGGLE COMPLETE
@app.route('/toggle/<int:id>')
def toggle(id):
    task = Task.query.get(id)
    if task:
        task.done = not task.done
        db.session.commit()
    return redirect('/')


# EDIT
@app.route('/edit/<int:id>', methods=['POST'])
def edit(id):
    task = Task.query.get(id)
    new_name = request.form.get('new_name')
    if task and new_name:
        task.name = new_name
        db.session.commit()
    return redirect('/')


if __name__ == '__main__':
    app.run()