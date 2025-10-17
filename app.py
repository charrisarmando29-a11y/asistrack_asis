import os
import uuid
from werkzeug.utils import secure_filename
from flask import Flask, request, redirect, url_for, render_template, session, flash,jsonify
import traceback
import psycopg2
from datetime import datetime
import psycopg2
import psycopg2.extras  

def get_db_connection():
    return psycopg2.connect(
        host="localhost",
        database="colegio",
        user="postgres",
        password="123456"
    )




for root, dirs, files in os.walk("templates"):
    for file in files:
        print(os.path.join(root, file))


UPLOAD_FOLDER = os.path.join("static", "uploads")
# IMPORTACIONES AL INICIO DEL ARCHIVO (solo una vez)

# ... otras importaciones necesarias ...

# --- CONFIGURACIÓN Y CONEXIÓN (solo una vez) ---
UPLOAD_FOLDER = os.path.join("static", "uploads")
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Solo UNA instancia de Flask
app = Flask(__name__) 
app.secret_key = 'tu_clave_secreta'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Definición ÚNICA y clara de la función conectar
def conectar():
    # Usa las variables de entorno o constantes definidas
    return psycopg2.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        database=os.environ.get('DB_NAME', 'colegio'),
        user=os.environ.get('DB_USER', 'your_user'),
        password=os.environ.get('DB_PASSWORD', 'your_password')
    )
# ... y la función desconectar ...

# Crear la carpeta si no existe
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

from datetime import date
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_NAME = os.environ.get('DB_NAME', 'colegio')
DB_USER = os.environ.get('DB_USER', 'your_user')
DB_PASSWORD = os.environ.get('DB_PASSWORD', 'your_password')

# --- 3. Database Connection Functions ---
def conectar():
    """Establishes a connection to the PostgreSQL database."""
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

def desconectar(conexion):
    """Closes the database connection."""
    if conexion:
        conexion.close()
app = Flask(__name__)
app.secret_key = 'tu_clave_secreta'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Crear la carpeta uploads si no existe
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

#gestion

app.secret_key = 'clave-super-secreta-y-unica'

@app.route('/Asistrack/editar_perfil', methods=['GET', 'POST'])
def editar_perfil():
    if 'usuario' not in session:
        return redirect(url_for('iniciar_sesion'))

    nombre_usuario = session['usuario']

    if request.method == 'POST':
        nombre = request.form.get('nombre')
        correo = request.form.get('correo')
        asignatura = request.form.get('asignatura')
        experiencia = request.form.get('experiencia')
        if experiencia:
            experiencia = int(experiencia)
        else:
            experiencia = None

        file = request.files.get('foto_perfil')
        filename = None
        save_path = None

        if file and file.filename and allowed_file(file.filename):
            ext = file.filename.rsplit('.', 1)[1].lower()
            filename = f"{uuid.uuid4().hex}.{ext}"  # nombre único
            save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(save_path)

        try:
            conexion = conectar()
            cursor = conexion.cursor()

            cursor.execute("SELECT id FROM profesor WHERE nombre_usuario = %s", (nombre_usuario,))
            existe = cursor.fetchone()

            if existe:
                if filename:
                    cursor.execute("""
                        UPDATE profesor
                        SET nombre=%s, correo=%s, asignatura=%s, experiencia=%s, foto_perfil=%s
                        WHERE nombre_usuario=%s
                    """, (nombre, correo, asignatura, experiencia, filename, nombre_usuario))
                else:
                    cursor.execute("""
                        UPDATE profesor
                        SET nombre=%s, correo=%s, asignatura=%s, experiencia=%s
                        WHERE nombre_usuario=%s
                    """, (nombre, correo, asignatura, experiencia, nombre_usuario))
            else:
                cursor.execute("""
                    INSERT INTO profesor (nombre_usuario, nombre, correo, asignatura, experiencia, foto_perfil)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (nombre_usuario, nombre, correo, asignatura, experiencia, filename))

            conexion.commit()
            return redirect(url_for('perfil_profesor'))

        except Exception as e:
            import traceback
            traceback.print_exc()
            return f"Error al guardar perfil: {e}"

        finally:
            if cursor:
                cursor.close()
            if conexion:
                desconectar(conexion)

    # Método GET: cargar datos actuales del perfil para el formulario
    try:
        conexion = conectar()
        cursor = conexion.cursor(cursor_factory=psycopg2.extras.DictCursor)

        cursor.execute("""
            SELECT nombre, correo, asignatura, experiencia, foto_perfil
            FROM profesor
            WHERE nombre_usuario = %s
        """, (nombre_usuario,))
        profesor = cursor.fetchone()

        if not profesor:
            profesor = {
                'nombre': '',
                'correo': '',
                'asignatura': '',
                'experiencia': '',
                'foto_perfil': ''
            }

        return render_template('editar_perfil.html', profesor=profesor)

    except Exception as e:
        import traceback
        traceback.print_exc()
        return f"Error al cargar perfil: {e}"

    finally:
        if 'cursor' in locals() and cursor:
            cursor.close()
        if 'conexion' in locals() and conexion:
            desconectar(conexion)

@app.route( '/Asistrack/Login' )
def Login():
    return render_template('Login.html')






# Conexión a la BD
def conectar():
    return psycopg2.connect(
        host="localhost",
        dbname="colegio",
        user="tu_usuario",     # <-- cámbialo
        password="tu_contraseña"  # <-- cámbialo
    )

# Ruta para renderizar la página de asistencia

# Ruta para agregar estudiantes desde fetch


@app.route('/Asistrack/cambiar_contraseña')
def cambiar_contraseña():
    return render_template('cambiar_contraseña.html')

@app.route('/Asistrack/crear_cuenta', methods=['GET', 'POST'])
def crear_cuenta():
    if request.method == 'POST':
        nombre_usuario = request.form.get("nombre_usuario")
        contra = request.form.get("contrasena")
        email = request.form.get("correo_electronico")
        rol = request.form.get("rol")

        try:
            conexion = conectar()
            cursor = conexion.cursor()

            consulta = """
                INSERT INTO usuario (nombre_usuario, contra, email, rol) VALUES (%s, %s, %s,%s)
            """
            datos = (nombre_usuario, contra, email, rol )

            cursor.execute(consulta, datos)
            conexion.commit()

            print("Cuenta creada correctamente")
            return redirect(url_for('iniciar_sesion'))

        except (Exception, psycopg2.Error) as error:
            return f"Error al crear la cuenta: {error}"

        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()
            if 'conexion' in locals() and conexion:
                desconectar(conexion)

    return render_template('crear_cuenta.html')

@app.route('/Asistrack/pagina_principal')
def pagina_principal():
    # Verifica si el usuario ha iniciado sesión
    if 'usuario' in session:
        nombre = session['usuario']
        # Renderiza la plantilla y le pasa el nombre del usuario
        return render_template('pagina_principal.html', nombre=nombre)
    else:
        # Si no hay sesión, redirige al usuario a la página de inicio de sesión materias
        return redirect(url_for('iniciar_sesion'))


# ⚙️ Función de conexión a la base de datos
def conectar():
    return psycopg2.connect(
        host="localhost",
        database="colegio",
        user="postgres",
        password="tu_contraseña"  # 👈 reemplaza con tu contraseña real
    )


# 🧩 Ruta principal para mostrar materias y cursos
@app.route("/gestion")
def gestion():
    conn = conectar()
    # ✅ usamos DictCursor para obtener diccionarios
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)

    # Materias
    cur.execute("SELECT id, nombre FROM materia ORDER BY id")
    materias = cur.fetchall()

    # Cursos por materia
    cursos_por_materia = {}
    for materia in materias:
        cur.execute("SELECT id, nombre FROM curso WHERE materia_id = %s", (materia["id"],))
        cursos_por_materia[materia["id"]] = cur.fetchall()

    conn.close()

    return render_template(
        "gestion.html",
        materias=materias,
        cursos_por_materia=cursos_por_materia
    )


# 🧩 Ruta para agregar una nueva materia
@app.route("/agregar_materia", methods=["POST"])
def agregar_materia():
    nombre = request.form.get("materia")

    if not nombre:
        flash("El nombre de la materia no puede estar vacío", "error")
        return redirect(url_for("gestion"))

    conn = conectar()
    cur = conn.cursor()
    cur.execute("INSERT INTO materia (nombre) VALUES (%s)", (nombre,))
    conn.commit()
    conn.close()

    flash("Materia agregada correctamente", "success")
    return redirect(url_for("gestion"))


# 🧩 Ruta para agregar un nuevo curso
@app.route("/agregar_curso", methods=["POST"])
def agregar_curso():
    materia_id = request.form.get("materia_id")
    curso_nombre = request.form.get("curso")

    if not materia_id or not curso_nombre:
        flash("Faltan datos para agregar el curso", "error")
        return redirect(url_for("gestion"))

    conn = conectar()
    cur = conn.cursor()
    cur.execute("INSERT INTO curso (nombre, materia_id) VALUES (%s, %s)", (curso_nombre, materia_id))
    conn.commit()
    conn.close()

    flash("Curso agregado correctamente", "success")
    return redirect(url_for("gestion"))


# 🧩 Ruta de asistencia (ejemplo, opcional)



#
@app.route("/asistencia/registrar_masiva", methods=["POST"])
def registrar_asistencia_masiva():
    curso_id = request.form.get("curso_id")
    conn = conectar()
    cur = conn.cursor()

    try:
        for key, estado in request.form.items():
            if key.startswith("estado_"):
                estudiante_id = key.split("_")[1]

                # Insertar o actualizar asistencia
                cur.execute("""
                    INSERT INTO asistencia (estudiante_id, curso_id, fecha, estado)
                    VALUES (%s, %s, %s, %s)
                    ON CONFLICT (estudiante_id, curso_id, fecha) DO UPDATE
                    SET estado = EXCLUDED.estado
                """, (estudiante_id, curso_id, date.today(), estado))

        conn.commit()
        flash("✅ Asistencia guardada correctamente.", "success")
    except Exception as e:
        conn.rollback()
        flash(f"❌ Error al guardar asistencia: {e}", "danger")
    finally:
        cur.close()
        desconectar(conn)

    return redirect(url_for("asistencia", curso_id=curso_id))



@app.route('/Asistrack/perfil_profesor')
def perfil_profesor():
    if 'usuario' not in session:
        return redirect(url_for('iniciar_sesion'))

    nombre_usuario = session['usuario']

    try:
        conexion = conectar()
        cursor = conexion.cursor(cursor_factory=psycopg2.extras.DictCursor)

        consulta = """
            SELECT nombre, correo, asignatura, experiencia, foto_perfil
            FROM profesor
            WHERE nombre_usuario = %s
        """
        cursor.execute(consulta, (nombre_usuario,))
        profesor = cursor.fetchone()


        if not profesor:
            profesor = {
                'nombre': None,
                'correo': None,
                'asignatura': None,
                'experiencia': None,
                'foto_perfil': None
            }

        return render_template('perfil_profesor.html', profesor=profesor)

    except Exception as e:
        import traceback
        traceback.print_exc()  # Imprime toda la traza del error en consola asistencia 
        return f"Error al obtener perfil: {str(e)}"

    finally:
        if cursor:
            cursor.close()
        if conexion:
            desconectar(conexion)

@app.route('/Asistrack/iniciar_sesion', methods=['GET', 'POST'])
def iniciar_sesion():
    print(">>> Ruta /Asistrack/iniciar_sesion llamada")

    if request.method == 'POST':
        print(">>> Método POST recibido")

        nombre_usuario = request.form.get("usuario")
        contra = request.form.get("contra")
        print(f">>> Datos recibidos: usuario={nombre_usuario}, contra={contra}")

        try:
            conexion = conectar()
            if conexion:
                # Usar DictCursor para acceder por nombre de columna
                cursor = conexion.cursor(cursor_factory=psycopg2.extras.DictCursor)

                consulta = "SELECT * FROM usuario WHERE nombre_usuario = %s AND contra = %s"
                cursor.execute(consulta, (nombre_usuario, contra))
                usuario_encontrado = cursor.fetchone()

                print(f">>> Resultado de búsqueda: {usuario_encontrado}")

                if usuario_encontrado:
                    session['usuario'] = usuario_encontrado['nombre_usuario']  # nombre_usuario
                    rol = usuario_encontrado['rol']  # rol

                    print(f">>> Usuario autenticado. Rol: {rol}")

                    if rol.strip().lower() == 'estudiante':
                        return redirect(url_for('pagina_estudiante'))
                    elif rol.strip().lower() == 'profesor':
                        return redirect(url_for('pagina_principal'))
                    elif rol.strip().lower() == 'administrador':
                        return redirect(url_for('pagina_admin'))
                    else:
                        print(">>> Rol no reconocido")
                        return render_template('iniciar_sesion.html', error=True)
                else:
                    print(">>> Usuario no encontrado o contraseña incorrecta")
                    return render_template('iniciar_sesion.html', error=True)

        except Exception as e:
            print(f">>> Error durante autenticación: {e}")
            return render_template('iniciar_sesion.html', error=True)

        finally:
            if 'cursor' in locals():
                cursor.close()
            if 'conexion' in locals():
                desconectar(conexion)

    # Para GET o si no hubo POST exitoso
    return render_template('iniciar_sesion.html')

@app.route('/Asistrack/pagina_admin')
def pagina_admin():
    return render_template("pagina_admin.html")

@app.route('/Asistrack/cerrar_sesion')
def cerrar_sesion():
    session.pop('usuario', None)  # Elimina la variable de sesión modulo
    return redirect(url_for('iniciar_sesion'))

@app.route('/Asistrack/pagina_estudiante')
def pagina_estudiante():
    return render_template("pagina_estudiante.html")

@app.route( '/Asistrack/visualizar' )
def visualizar():
    return render_template('visualizar.html')
@app.route('/Asistrack/comentario', methods=['GET', 'POST'])
def comentario():
    if request.method == 'POST':
        texto = request.form.get('comentario', '').strip()
        if not texto:
            return "Por favor escribe algo antes de enviar el comentario.", 400

        try:
            conexion = conectar()
            cur = conexion.cursor()

            # Insertar el comentario en la base de datos
            cur.execute("INSERT INTO comentarios (texto) VALUES (%s)", (texto,))
            conexion.commit()
            cur.close()
            desconectar(conexion)
           
        except Exception as e:
            import traceback
            traceback.print_exc()
            return f"Ocurrió un error al guardar tu comentario: {str(e)}"

    # GET, mostrar el formulario
    return render_template('comentarios.html')


@app.route('/Asistrack/visualizar_admin')
def visualizar_admin():
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        # Cambiar 'comentario' por 'texto'
        cursor.execute("SELECT id, texto FROM comentarios ORDER BY id DESC")
        comentarios = cursor.fetchall()

        cursor.close()
        desconectar(conexion)
        return render_template('visualizar_admin.html', comentarios=comentarios)
    except Exception as e:
        return f"Error al cargar los comentarios: {e}"



@app.route( '/Asistrack/configuracion' )
def configuracion():
    return render_template('configuracion.html')

@app.route( '/Asistrack/listar' )
def listar():
    return render_template('listar.html')

@app.route( '/Asistrack/Guardar' )
def Guardar():
    return render_template('Guardar.html')

@app.route( '/Asistrack/Regristrar' )
def Regristrar():
    return render_template('Regristrar.html')

@app.route( '/Asistrack/modulos_profesor' )
def modulos_profesor():
    return render_template('modulos_profesor.html')

@app.route( '/Asistrack/modulo' )
def modulo():
    return render_template('modulo.html')

@app.route('/Asistrack/usuarios')
def mostrar_usuarios():
    try:
        conexion = conectar()  # Conectamos a la BD colegio
        cursor = conexion.cursor()
        cursor.execute("SELECT id, nombre_usuario, email FROM usuario")
        filas = cursor.fetchall()

        usuarios = []
        for fila in filas:
            usuarios.append({
                'id': fila[0],
                'nombre': fila[1],
                'email': fila[2]
            })

        return render_template('usuarios.html', usuarios=usuarios)
     
    except Exception as error:
        print("Error al obtener usuarios:", error)
        return "Error al obtener usuarios"

    finally:
        if cursor:
            cursor.close()
        if conexion:
            desconectar(conexion)

from config import get_db_connection
@app.route("/Asistrack/excusas")
def obtener_excusa():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM excusas")
        excusas = cur.fetchall()
        cur.close()
        conn.close()

        return render_template("ver_excusas.html", excusas=excusas)
    except Exception as e:
        print(f"❌ Error al obtener excusas:", e)
        return f"❌ Error al obtener excusas: {e}"


@app.route("/Asistrack/visualizacion_profesor")
def visualizacion_profesor():
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM excusas ORDER BY id ASC")
        excusas = cursor.fetchall()
        return render_template("visualizacion_profesor.html", excusas=excusas)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return f"Error al obtener las excusas: {str(e)}"
    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conexion' in locals():
            desconectar(conexion)

# Añadir estudiante
@app.route("/Asistrack/visualizacion_profesor/add", methods=["POST"])
def add_estudiante():
    estudiante = request.form["estudinate"]
    curso = request.form["curso"]
    materia = request.form["materia"]
    fecha = request.form["fecha"]
    estado = request.form["estado"]
    conn = conectar()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO estudiantes (estudiante,curso,materia,fecha, estado)
        VALUES (%s, %s, %s, %s, %s)
    """, (estudiante,curso,materia,fecha, estado))
    conn.commit()
    cur.close()
    conn.close()
    return redirect("visualizacion_profesor.html")

# Editar estudiante
@app.route("/Asistrack/visualizacion_profesor/edit/<int:est_id>", methods=["POST"])
def edit_estudiante(est_id):
    estudiante = request.form["estudinate"]
    curso = request.form["curso"]
    materia = request.form["materia"]
    fecha = request.form["fecha"]
    estado = request.form["estado"]
    conn = conectar()
    cur = conn.cursor()
    cur.execute("""
        UPDATE estudiantes
        SET estudiante=%s,curso=%s,materia=%s,fecha=%s, estado=%s
        WHERE id=%s
    """, (estudiante,curso,materia,fecha, estado))
    conn.commit()
    cur.close()
    conn.close()
    return redirect("/visualizacion_profesor")

# Borrar estudiante Curso 
@app.route("/Asistrack/visualizacion_profesor/delete/<int:est_id>", methods=["POST"])
def delete_estudiante(est_id):
    conn = conectar()
    cur = conn.cursor()
    cur.execute("DELETE FROM estudiantes WHERE id=%s", (est_id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for("visualizacion_profesor"))

def obtener_visualizacion_profesor():
    conn = psycopg2.connect(
        user="postgres",
        password="123456",
        host="localhost",
        port="5432",
        database="colegio"
    )
    cur = conn.cursor()
    cur.execute("SELECT * FROM excusas")
    excusas = cur.fetchall()
    conn.close()
    return excusas

@app.route( '/Asistrack/modulo_estudiante' )
def modulo_estudiante():
    return render_template('modulo_estudiante.html')

@app.route('/Asistrack/excusa', methods=['GET', 'POST'])
def recibir_excusa():
    if request.method == 'POST':
        nombre = request.form.get('student_name', '').strip()
        grado = request.form.get('grade', '').strip()
        curso = request.form.get('curso', '').strip()
        motivo = request.form.get('motivo', '').strip()
        fecha = datetime.now()
        estado = "Pendiente"

        archivo = request.files.get('attachment')
        archivo_nombre = ""

        if archivo and archivo.filename != '':
            archivo_nombre = secure_filename(archivo.filename)
            archivo.save(os.path.join(app.config['UPLOAD_FOLDER'], archivo_nombre))

        # Guardar en la base de datos PostgreSQL
        conn = conectar()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO excusas (student_name, grade, curso, motivo, attachment, fecha, estado)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (nombre, grado, curso, motivo, archivo_nombre, fecha, estado))
        conn.commit()
        cur.close()
        conn.close()

        flash("✅ Excusa enviada correctamente.")
        return redirect(url_for('recibir_excusa'))  # vuelve al formulario

    # Si es GET, mostrar el formulario
    return render_template("excusas.html")


    # Si es GET, mostrar el formulario
    return render_template("excusa.html")
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def conectar():
    try:
        conexion = psycopg2.connect(
            user="postgres",
            password="123456",   # 👈 tu contraseña
            host="localhost",
            port="5432",
            database="colegio"
        )
        return conexion
    except (Exception, psycopg2.Error) as error:
        print("❌ Error al conectar a PostgreSQL:", error)
        return None


# Ruta para mostrar el perfil
@app.route("/Asistrack/perfil_estudiante")
def perfil_estudiante():
    conn = conectar()
    estudiante = None

    if conn:
        cur = conn.cursor()
        cur.execute("SELECT id, nombre, edad, grado, correo, foto_perfil FROM perfil_estudiante LIMIT 1;")
        row = cur.fetchone()
        if row:
            estudiante = {
                "id": row[0],
                "nombre": row[1],
                "edad": row[2],
                "grado": row[3],
                "correo": row[4],
                "foto_perfil": row[5]
            }
        cur.close()
        conn.close()

    return render_template("perfil_estudiante.html", estudiante=estudiante)


# Ruta para guardar los datos del formulario
@app.route("/Asistrack/guardar_perfil", methods=["POST"])
def guardar_perfil():
    nombre = request.form.get("nombre")
    edad = request.form.get("edad")
    grado = request.form.get("grado")
    correo = request.form.get("correo")
    foto = request.files.get("foto")

    filename = None
    foto_path = None

    if foto and foto.filename != '':
        filename = secure_filename(foto.filename)
        foto.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        foto_path = f"uploads/{filename}"  # ✅ solo ruta relativa
    else:
        # Si no se subió una foto nueva, conservar la que ya tiene el estudiante
        estudiante = obtener_estudiante()  # 🔥 función que recupera el perfil
        if estudiante and estudiante.get("foto_perfil"):
            foto_path = estudiante["foto_perfil"]
        else:
            foto_path = None

    conn = conectar()
    if conn:
        cur = conn.cursor()
        cur.execute("SELECT id FROM perfil_estudiante LIMIT 1;")
        row = cur.fetchone()

        if row:
            cur.execute("""
                UPDATE perfil_estudiante
                SET nombre=%s, edad=%s, grado=%s, correo=%s, foto_perfil=%s
                WHERE id=%s
            """, (nombre, edad, grado, correo, foto_path, row[0]))
        else:
            cur.execute("""
                INSERT INTO perfil_estudiante (nombre, edad, grado, correo, foto_perfil)
                VALUES (%s, %s, %s, %s, %s)
            """, (nombre, edad, grado, correo, foto_path))

        conn.commit()
        cur.close()
        conn.close()

    return redirect(url_for("perfil_estudiante"))
def obtener_estudiante():
    conn = conectar()
    if conn:
        cur = conn.cursor()
        cur.execute("SELECT id, nombre, edad, grado, correo, foto_perfil FROM perfil_estudiante LIMIT 1;")
        row = cur.fetchone()
        cur.close()
        conn.close()

        if row:
            return {
                "id": row[0],
                "nombre": row[1],
                "edad": row[2],
                "grado": row[3],
                "correo": row[4],
                "foto_perfil": row[5]
            }
    return None

@app.route("/Asistrack/guardar_perfil_profesor", methods=["POST"])
def guardar_perfil_profesor():
    nombre = request.form.get("nombre")
    correo = request.form.get("correo")
    asignatura = request.form.get("asignatura")
    experiencia = request.form.get("experiencia")
    foto = request.files.get("foto")

    filename = None
    foto_path = None

    if foto and foto.filename != '':
        # Guardar nueva foto
        filename = secure_filename(foto.filename)
        foto.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        foto_path = filename   # 👈 Guardamos solo el nombre
    else:
        # Mantener foto anterior si existe
        profesor = obtener_profesor()
        if profesor and profesor.get("foto_perfil"):
            foto_path = profesor["foto_perfil"]

    conn = conectar()
    if conn:
        cur = conn.cursor()
        cur.execute("SELECT id FROM perfil_profesor LIMIT 1;")
        row = cur.fetchone()

        if row:
            cur.execute("""
                UPDATE perfil_profesor
                SET nombre=%s, correo=%s, asignatura=%s, experiencia=%s, foto_perfil=%s
                WHERE id=%s
            """, (nombre, correo, asignatura, experiencia, foto_path, row[0]))
        else:
            cur.execute("""
                INSERT INTO perfil_profesor (nombre, correo, asignatura, experiencia, foto_perfil)
                VALUES (%s, %s, %s, %s, %s)
            """, (nombre, correo, asignatura, experiencia, foto_path))

        conn.commit()
        cur.close()
        conn.close()

    return redirect(url_for("perfil_profesor"))
def obtener_profesor():
    conn = conectar()
    profesor = None
    if conn:
        cur = conn.cursor()
        cur.execute("SELECT id, nombre, correo, asignatura, experiencia, foto_perfil FROM perfil_profesor LIMIT 1;")
        row = cur.fetchone()
        if row:
            profesor = {
                "id": row[0],
                "nombre": row[1],
                "correo": row[2],
                "asignatura": row[3],
                "experiencia": row[4],
                "foto_perfil": row[5]
            }
        cur.close()
        conn.close()
    return profesor

import os


@app.route("/visualizacion_estudiante")
def visualizacion_estudiante():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT DISTINCT 
            m.nombre AS materia, 
            e.nombre AS estudiante, 
            a.estado, 
            a.fecha
        FROM asistencia a
        JOIN estudiante e ON a.estudiante_id = e.id
        JOIN curso c ON a.curso_id = c.id
        JOIN materia m ON c.materia_id = m.id
        ORDER BY a.fecha DESC;
    """)
    asistencia = cur.fetchall()
    cur.close()
    conn.close()
    return render_template("visualizacion_estudiante.html", asistencia=asistencia)

@app.route("/asistencia/<int:curso_id>", methods=["GET", "POST"])
def asistencia(curso_id):
    try:
        conn = conectar()
        cur = conn.cursor()

        # Si el formulario fue enviado (POST)
        if request.method == "POST":
            for key, value in request.form.items():
                if key.startswith("asistencia_"):
                    estudiante_id = key.split("_")[1]
                    estado = value
                    fecha = datetime.now()

                    # Inserta o actualiza asistencia
                    cur.execute("""
                        INSERT INTO asistencia (estudiante_id, curso_id, fecha, estado)
                        VALUES (%s, %s, %s, %s)
                        ON CONFLICT (estudiante_id, curso_id, fecha)
                        DO UPDATE SET estado = EXCLUDED.estado;
                    """, (estudiante_id, curso_id, fecha, estado))

            conn.commit()
            cur.close()
            conn.close()
            flash("✅ Asistencia guardada correctamente.")
            return redirect(url_for("asistencia", curso_id=curso_id))

        # Si solo está viendo la lista (GET)
        cur.execute("""
            SELECT id, nombre
            FROM estudiante
            WHERE curso_id = %s
            ORDER BY id;
        """, (curso_id,))
        estudiantes = cur.fetchall()

        cur.close()
        conn.close()

        return render_template("asistencia.html", curso_id=curso_id, estudiantes=estudiantes)

    except Exception as e:
        import traceback
        traceback.print_exc()
        return f"❌ Error al mostrar o guardar asistencia: {e}"
# ... (en tu función conectar)


@app.route("/curso/<int:curso_id>/estudiantes")
def obtener_estudiantes_curso(curso_id):
    import traceback
    try:
        conn = conectar()
        cur = conn.cursor()

        cur.execute("SELECT id, nombre FROM estudiante WHERE curso_id = %s", (curso_id,))
        estudiantes = cur.fetchall()

        cur.close()
        conn.close()

        # Devolver lista vacía si no hay estudiantes
        estudiantes_list = [{"id": e[0], "nombre": e[1]} for e in estudiantes] if estudiantes else []

        return jsonify(estudiantes_list)

    except Exception as e:
        print("ERROR DETECTADO:", e)
        traceback.print_exc()
        return jsonify({"mensaje": "Error interno del servidor"}), 500
 
@app.route("/Asistrack/estudiantes/agregar", methods=["POST"])
def agregar_estudiante():
    try:
        data = request.get_json()  # <-- leer JSON
        nombre = data.get("nombre")
        curso_id = data.get("curso_id")

        if not nombre or not curso_id:
            return jsonify({"mensaje": "Faltan datos"}), 400

        curso_id = int(curso_id)

        conn = conectar()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO estudiante (nombre, curso_id) VALUES (%s, %s) RETURNING id;",
            (nombre, curso_id)
        )
        nuevo_id = cur.fetchone()[0]
        conn.commit()
        cur.close()
        conn.close()

        return jsonify({"mensaje": f"Estudiante '{nombre}' agregado con éxito", "id": nuevo_id})

    except Exception as e:
        print("Error al guardar estudiante:", e)
        import traceback; traceback.print_exc()
        return jsonify({"mensaje": "Error interno del servidor"}), 500
from datetime import datetime
from flask import render_template, request, redirect, url_for, jsonify, flash

@app.route("/asistencia/guardar", methods=["POST"])
def guardar_asistencia():
    try:
        data = request.get_json()
        curso_id = data.get("curso_id")
        asistencia = data.get("asistencia")

        if not curso_id or not asistencia:
            return jsonify({"mensaje": "Datos incompletos"}), 400

        conn = conectar()
        cur = conn.cursor()

        for estudiante_id, estado in asistencia.items():
            # Verifica si ya existe registro de asistencia hoy
            cur.execute("""
                SELECT id FROM asistencia
                WHERE estudiante_id = %s AND curso_id = %s AND fecha = CURRENT_DATE
            """, (estudiante_id, curso_id))
            existe = cur.fetchone()

            if existe:
                # 🔄 Actualiza si ya existe
                cur.execute("""
                    UPDATE asistencia
                    SET estado = %s
                    WHERE id = %s
                """, (estado, existe[0]))
            else:
                # 🆕 Inserta nuevo registro
                cur.execute("""
                    INSERT INTO asistencia (estudiante_id, curso_id, estado, fecha)
                    VALUES (%s, %s, %s, CURRENT_DATE)
                """, (estudiante_id, curso_id, estado))

        conn.commit()
        cur.close()
        conn.close()

        return jsonify({"mensaje": "✅ Asistencia guardada correctamente."})

    except Exception as e:
        print("❌ Error al guardar asistencia:", e)
        return jsonify({"mensaje": f"Error al guardar asistencia: {e}"}), 500

@app.route("/materias/agregar", methods=["POST"])
def gestionar_materias():
    nombre = request.form.get("materia")

    if not nombre:
        return "Error: No se recibió ninguna materia", 400

    try:
        conn = conectar()
        cur = conn.cursor()

        # 👇 Verificar si ya existe la materia
        cur.execute("SELECT * FROM materia WHERE nombre = %s;", (nombre,))
        existente = cur.fetchone()

        if existente:
            flash("La materia ya existe.", "warning")
        else:
            cur.execute("INSERT INTO materia (nombre) VALUES (%s);", (nombre,))
            conn.commit()
            flash("Materia agregada correctamente.", "success")

    except Exception as e:
        print("Error:", e)
        conn.rollback()
    finally:
        cur.close()
        conn.close()

    return redirect(url_for("gestion"))

if __name__ == "__main__":
    app.run(debug=True)

    
