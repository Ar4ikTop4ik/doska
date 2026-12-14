from flask import Flask, render_template, request, redirect, url_for
from classes.object import Object

forOBJ = []

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', obj=forOBJ)

@app.route('/obj/<int:obj_id>')
def obj_detail(object_id):
    return render_template('obj_detail.html', obj=(Object, object_id))

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        try:    
            obj = Object(
            name = request.form['name'],
            opisanie = request.form['opisanie'],
            price = float(request.form['price']),
        )
    
        except Exception as e:
            return render_template('create.html', error=e)
    
        forOBJ.append(obj)
        print(forOBJ)
    
        return redirect(url_for('index'))

    return render_template('create.html')