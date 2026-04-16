from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route('/')
def index():
    return render_template('index.html', tasks=tasks)


@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    if task:
        tasks.append({'name': task, 'done': False})
    
    return redirect('/')   # 🔥 MUST BE HERE


@app.route('/skip/<int:id>')
def skip(id):
    if id < len(tasks):
        tasks.pop(id)
    
    return redirect('/')   # 🔥 MUST BE HERE


@app.route('/complete/<int:id>')
def complete(id):
    if id < len(tasks):
        tasks[id]['done'] = True
    
    return redirect('/')   # 🔥 MUST BE HERE


if __name__ == '__main__':
    app.run(debug=True)