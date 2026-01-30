import sqlite3
from flask import Flask, render_template
app = Flask(__name__)
def get_db():
    con = sqlite3.connect('data.db')
    cursor = con.cursor()


    return cursor



@app.route('/')
def index():
    conn = get_db()
    table_name = 'medicines'
    conn.execute('select * from medicines')
    columns = [description[0] for description in conn.description]
    rows = conn.fetchall()
    conn.close()
    return render_template('index.html', table_name = table_name,
                           columns = columns,
                           rows= rows)


@app.route('/search/')
def search():
    first = request.args.get('select')
    second = request.args.get('text')
    conn = get_db()
    conn.execute('select * from medicines')
    columns = [description[0] for description in conn.description]
    rows = conn.fetchall()
    q=''

    for i in range(len(columns)):
        if first == 'по названию':
            conn.execute('select * from medicines where name=?', (second,))

    q = conn.fetchall()




    conn.close()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
