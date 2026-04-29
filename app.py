from flask import Flask, render_template, request, redirect



app = Flask(__name__)



# List to store tasks in memory

todos = []



@app.route('/')

def index():

    # HTML structured to match the 'Todo List' design in the PDF deliverable

    html = """

    <html>

    <head><title>Python Todo App</title></head>

    <body>

        <h1>Todo List</h1>

        <form action="/add" method="post">

            <input name="todo" placeholder="Enter a new task" required>

            <button type="submit">Add Task</button>

        </form>

        <ul>

    """

    for i, todo in enumerate(todos):

        # Adding 'Complete' and 'Delete' buttons to match the PDF exactly

        html += f"<li>{todo} <button>Complete</button> <a href='/delete/{i}'><button>Delete</button></a></li>"

    

    html += """

        </ul>

    </body>

    </html>

    """

    return html



@app.route('/add', methods=['POST'])

def add():

    
 # Retrieve the task from the form input named 'todo'
    todo = request.form.get('todo')
    if todo:
        todos.append(todo)
    return redirect('/')

@app.route('/delete/<int:index>')
def delete(index):
    # Remove task if the index exists
    if 0 <= index < len(todos):
        todos.pop(index)
    return redirect('/')

if __name__ == "__main__":
    # Standard Flask run configuration for Docker
    app.run(host='0.0.0.0', port=5000)
