from flask import Flask, render_template, request, redirect
import mysql.connector
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = 'static/upload'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_bola"
)

# TAMPIL DATA
@app.route('/')
def index():
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM pemain")
    data = cursor.fetchall()
    return render_template('index.html', pemain=data)

# TAMBAH DATA
@app.route('/tambah', methods=['GET','POST'])
def tambah():
    if request.method == 'POST':
        nama = request.form['nama']
        klub = request.form['klub']
        posisi = request.form['posisi']
        nomor = request.form['nomor_punggung']

        file = request.files['foto']
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        cursor = db.cursor()
        cursor.execute("INSERT INTO pemain (nama, klub, posisi, nomor_punggung, foto) VALUES (%s,%s,%s,%s,%s)",
                       (nama, klub, posisi, nomor, filename))
        db.commit()

        return redirect('/')

    return render_template('tambah.html')

# EDIT DATA
@app.route('/edit/<int:id>', methods=['GET','POST'])
def edit(id):
    cursor = db.cursor(dictionary=True)

    if request.method == 'POST':
        nama = request.form['nama']
        klub = request.form['klub']
        posisi = request.form['posisi']
        nomor = request.form['nomor_punggung']

        file = request.files['foto']

        if file.filename != "":
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            cursor.execute("UPDATE pemain SET nama=%s, klub=%s, posisi=%s, nomor_punggung=%s, foto=%s WHERE id=%s",
                           (nama, klub, posisi, nomor, filename, id))
        else:
            cursor.execute("UPDATE pemain SET nama=%s, klub=%s, posisi=%s, nomor_punggung=%s WHERE id=%s",
                           (nama, klub, posisi, nomor, id))

        db.commit()
        return redirect('/')

    cursor.execute("SELECT * FROM pemain WHERE id=%s", (id,))
    data = cursor.fetchone()

    return render_template('edit.html', p=data)

# HAPUS DATA
@app.route('/hapus/<int:id>')
def hapus(id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM pemain WHERE id=%s", (id,))
    db.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)