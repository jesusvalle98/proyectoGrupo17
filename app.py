import os
from dotenv import load_dotenv
from flask import Flask, request, jsonify, render_template
from flask_mysqldb import MySQL
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity, get_jwt
from werkzeug.security import check_password_hash, generate_password_hash
load_dotenv(override=True)

app = Flask(__name__, template_folder='templates', static_folder='static')

app.config['MYSQL_HOST'] = os.environ['DB_HOST']
app.config['MYSQL_USER'] = os.environ['DB_USER']
app.config['MYSQL_PASSWORD'] = os.environ['DB_PASSWORD']
app.config['MYSQL_DB'] = os.environ['DB_NAME']
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'
app.config['JWT_SECRET_KEY'] = os.environ['JWT_SECRET']

mysql = MySQL(app)
jwt = JWTManager(app)


@app.route('/')
def inicio():
    return render_template('main/dashboard.html')
@app.route('/form-login', methods=['GET'])
def login_form():
    return render_template('auth/login.html')

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data['email']
    password = data['password']
    cursor = mysql.connection.cursor()
    sql = "SELECT * FROM usuario WHERE email = %s"
    cursor.execute(sql, (email,))
    usuario = cursor.fetchone()
    cursor.close()
    if usuario and check_password_hash(usuario['password_hash'], password):
        token = create_access_token(identity=str(usuario['id_usuario']), additional_claims={"rol": usuario['rol']})
        return jsonify(access_token=token)
    return jsonify({"error": "credenciales incorrectas"}), 401


@app.route('/api/usuario-actual', methods=['GET'])
@jwt_required()
def usuario_actual():
    id_usuario = get_jwt_identity()
    cursor = mysql.connection.cursor()
    sql = "SELECT id_usuario, nombre, email, rol FROM usuario WHERE id_usuario = %s"
    cursor.execute(sql, (id_usuario,))
    usuario = cursor.fetchone()
    cursor.close()
    return jsonify(usuario), 200


@app.route('/dashboard')
def dashboard():
    return render_template('main/dashboard.html')


@app.route('/puntos_acopio')
def listar_puntos():
    return render_template('puntos/listar.html')


@app.route('/api/puntos', methods=['GET'])
@jwt_required()
def obtener_puntos():
    cursor = mysql.connection.cursor()
    sql = "SELECT id_punto, nombre, direccion FROM punto_acopio ORDER BY id_punto DESC"
    cursor.execute(sql)
    puntos = cursor.fetchall()
    cursor.close()
    return jsonify(puntos), 200


@app.route('/puntos/nuevo')
def nuevo_punto():
    return render_template('puntos/formulario.html')



@app.route('/api/puntos', methods=['POST'])
@jwt_required()
def registrar_punto():
    rol = get_jwt()
    if rol['rol'] != 'admin':
        return jsonify({"error": "No tienes permiso para registrar puntos"}), 403
    datos = request.get_json()
    nombre = datos.get('nombre')
    direccion = datos.get('direccion')
    cursor = mysql.connection.cursor()
    sql = "INSERT INTO punto_acopio (nombre, direccion) VALUES (%s, %s)"
    cursor.execute(sql, (nombre, direccion))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"mensaje": "Punto de acopio registrado correctamente"}), 201



@app.route('/puntos/editar/<int:id_punto>')
def editar_punto(id_punto):
    return render_template("puntos/editar.html", id_punto=id_punto)


@app.route('/api/puntos/<int:id_punto>', methods=['GET'])
@jwt_required()
def obtener_punto(id_punto):
    cursor = mysql.connection.cursor()
    sql = "SELECT * FROM punto_acopio WHERE id_punto = %s"
    cursor.execute(sql, (id_punto,))
    punto = cursor.fetchone()
    cursor.close()
    if punto is None:
        return jsonify({"error": "Punto de acopio no encontrado"}), 404
    return jsonify(punto)


@app.route('/api/puntos/<int:id_punto>', methods=['PUT'])
@jwt_required()
def modificar_punto(id_punto):
    rol = get_jwt()
    if rol['rol'] != 'admin':
        return jsonify({"error": "No tienes permiso para modificar puntos"}), 403
    datos = request.get_json()
    nombre = datos.get('nombre')
    direccion = datos.get('direccion')
    cursor = mysql.connection.cursor()
    sql = "UPDATE punto_acopio SET nombre = %s, direccion = %s WHERE id_punto = %s"
    cursor.execute(sql, (nombre, direccion, id_punto))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"mensaje": "Punto de acopio modificado correctamente"}), 200


@app.route('/api/puntos/<int:id_punto>', methods=['DELETE'])
@jwt_required()
def eliminar_punto(id_punto):
    rol = get_jwt()
    if rol['rol'] != 'admin':
        return jsonify({"error": "No tienes permiso para eliminar puntos"}), 403
    cursor = mysql.connection.cursor()
    sql = "SELECT id_entrega FROM entrega WHERE id_punto = %s"
    cursor.execute(sql, (id_punto,))
    entrega = cursor.fetchone()
    if entrega:
        cursor.close()
        return jsonify({"error": "No se puede eliminar el punto porque tiene entregas registradas"}), 400
    sql = "DELETE FROM punto_acopio WHERE id_punto = %s"
    cursor.execute(sql, (id_punto,))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"mensaje": "Punto de acopio eliminado correctamente"}), 200


@app.route('/materiales')
def listar_materiales():
    return render_template('materiales/listar.html')


@app.route('/api/materiales', methods=['GET'])
@jwt_required()
def obtener_materiales():
    cursor = mysql.connection.cursor()
    sql = "SELECT id_tipo, nombre FROM tipo_material ORDER BY id_tipo DESC"
    cursor.execute(sql)
    materiales = cursor.fetchall()
    cursor.close()
    return jsonify(materiales), 200


@app.route('/materiales/nuevo')
def nuevo_material():
    return render_template('materiales/formulario.html')


@app.route('/api/materiales', methods=['POST'])
@jwt_required()
def registrar_material():
    rol = get_jwt()
    if rol['rol'] != 'admin':
        return jsonify({"error": "No tienes permiso para registrar materiales"}), 403
    datos = request.get_json()
    nombre = datos.get('nombre')
    if not nombre or nombre.strip() == "":
        return jsonify({"error": "Ingrese el nombre del material"}), 400
    cursor = mysql.connection.cursor()
    sql = "INSERT INTO tipo_material (nombre) VALUES (%s)"
    cursor.execute(sql, (nombre,))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"mensaje": "Material registrado correctamente"}), 201


@app.route('/materiales/editar/<int:id_tipo>')
def editar_material(id_tipo):
    return render_template('materiales/editar.html', id_tipo=id_tipo)



@app.route('/api/materiales/<int:id_tipo>', methods=['GET'])
@jwt_required()
def obtener_material(id_tipo):
    cursor = mysql.connection.cursor()
    sql = "SELECT * FROM tipo_material WHERE id_tipo = %s"
    cursor.execute(sql, (id_tipo,))
    material = cursor.fetchone()
    cursor.close()
    if material is None:
        return jsonify({"error": "Material no encontrado"}), 404
    return jsonify(material), 200


@app.route('/api/materiales/<int:id_tipo>', methods=['PUT'])
@jwt_required()
def modificar_material(id_tipo):
    rol = get_jwt()
    if rol['rol'] != 'admin':
        return jsonify({"error": "No tienes permiso para modificar materiales"}), 403
    datos = request.get_json()
    nombre = datos.get('nombre')
    if not nombre or nombre.strip() == "":
        return jsonify({"error": "Ingrese el nombre del material"}), 400
    cursor = mysql.connection.cursor()
    sql = "UPDATE tipo_material SET nombre = %s WHERE id_tipo = %s"
    cursor.execute(sql, (nombre, id_tipo))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"mensaje": "Material modificado correctamente"}), 200


@app.route('/api/materiales/<int:id_tipo>', methods=['DELETE'])
@jwt_required()
def eliminar_material(id_tipo):
    rol = get_jwt()
    if rol['rol'] != 'admin':
        return jsonify({"error": "No tienes permiso para eliminar materiales"}), 403
    cursor = mysql.connection.cursor()
    sql = "SELECT id_entrega FROM entrega WHERE id_tipo = %s"
    cursor.execute(sql, (id_tipo,))
    entrega = cursor.fetchone()
    if entrega:
        cursor.close()
        return jsonify({"error": "No se puede eliminar el material porque tiene entregas registradas"}), 400
    sql = "DELETE FROM tipo_material WHERE id_tipo = %s"
    cursor.execute(sql, (id_tipo,))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"mensaje": "Material eliminado correctamente"}), 200



@app.route('/entregas')
def listar_entregas():
    return render_template('entregas/listar.html')


@app.route('/api/entregas', methods=['GET'])
@jwt_required()
def obtener_entregas():
    cursor = mysql.connection.cursor()
    sql = """
        SELECT e.id_entrega, e.fecha, e.responsable, e.peso_kg, e.estado, p.nombre AS punto, m.nombre AS material FROM entrega e 
        INNER JOIN punto_acopio p ON e.id_punto = p.id_punto
        INNER JOIN tipo_material m
            ON e.id_tipo = m.id_tipo
        ORDER BY e.fecha DESC, e.id_entrega DESC    """
    cursor.execute(sql)
    entregas = cursor.fetchall()
    cursor.close()

    return jsonify(entregas), 200

@app.route('/entregas/nuevo')
def nueva_entrega():
    return render_template('entregas/registrar.html')



@app.route('/api/entregas', methods=['POST'])
@jwt_required()
def registrar_entrega():
    datos = request.get_json()
    responsable = datos.get('responsable')
    fecha = datos.get('fecha')
    peso_kg = datos.get('peso_kg')
    id_punto = datos.get('id_punto')
    id_tipo = datos.get('id_tipo')
    id_usuario = get_jwt_identity()
    cursor = mysql.connection.cursor()
    sql = "INSERT INTO entrega (fecha, responsable, peso_kg, estado, id_punto, id_tipo, id_usuario) VALUES (%s, %s, %s, 'almacenado', %s, %s, %s)"
    cursor.execute(sql, (fecha, responsable.strip(), peso_kg, id_punto, id_tipo, id_usuario))
    mysql.connection.commit()
    cursor.close()
    return jsonify({
        "mensaje": "Entrega registrada correctamente"
    }), 201



@app.route('/retiros')
def listar_retiros():
    return render_template('retiros/listar.html')


@app.route('/retiros/nuevo')
def nuevo_retiro():
    return render_template('retiros/registrar.html')



@app.route('/api/entregas-disponibles', methods=['GET'])
@jwt_required()
def obtener_entregas_disponibles():
    cursor = mysql.connection.cursor()
    sql = "SELECT e.id_entrega, e.fecha, e.peso_kg, e.responsable, p.nombre AS punto, m.nombre AS material FROM entrega e INNER JOIN punto_acopio p ON e.id_punto = p.id_punto INNER JOIN tipo_material m ON e.id_tipo = m.id_tipo WHERE e.estado = 'almacenado' AND e.id_retiro IS NULL ORDER BY e.fecha DESC "
    cursor.execute(sql)
    entregas = cursor.fetchall()
    cursor.close()
    return jsonify(entregas), 200


@app.route('/api/retiros', methods=['POST'])
@jwt_required()
def registrar_retiro():
    datos = request.get_json()
    fecha_retiro = datos.get('fecha_retiro')
    destino = datos.get('destino')
    entregas = datos.get('entregas')
    id_usuario = get_jwt_identity()
    cursor = mysql.connection.cursor()
    mysql.connection.begin()
    marcadores = ','.join(['%s'] * len(entregas))
    sql = f"SELECT id_entrega FROM entrega WHERE id_entrega IN ({marcadores}) AND estado = 'almacenado' AND id_retiro IS NULL FOR UPDATE"
    cursor.execute(sql, tuple(entregas))
    disponibles = cursor.fetchall()
    sql = "INSERT INTO retiro (fecha_retiro, destino, id_usuario) VALUES (%s, %s, %s)"
    cursor.execute(sql, (fecha_retiro, destino.strip(), id_usuario))
    id_retiro = cursor.lastrowid
    sql = f"UPDATE entrega SET estado = 'retirado', id_retiro = %s WHERE id_entrega IN ({marcadores}) AND estado = 'almacenado' AND id_retiro IS NULL"
    cursor.execute(sql, (id_retiro, *entregas))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"mensaje": "Retiro registrado correctamente","id_retiro": id_retiro }), 201




@app.route('/api/retiros', methods=['GET'])
@jwt_required()
def obtener_retiros():
    cursor = mysql.connection.cursor()
    sql = """
        SELECT
            r.id_retiro,
            r.fecha_retiro,
            r.destino,
            u.nombre AS responsable,
            COUNT(e.id_entrega) AS cantidad_entregas,
            COALESCE(SUM(e.peso_kg), 0) AS peso_total
        FROM retiro r
        INNER JOIN usuario u
            ON r.id_usuario = u.id_usuario
        LEFT JOIN entrega e
            ON r.id_retiro = e.id_retiro
        GROUP BY
            r.id_retiro,
            r.fecha_retiro,
            r.destino,
            u.nombre
        ORDER BY r.fecha_retiro DESC, r.id_retiro DESC
    """
    cursor.execute(sql)
    retiros = cursor.fetchall()
    cursor.close()
    return jsonify(retiros), 200


@app.route('/reportes')
def listar_reportes():
    return render_template('reportes/listar.html')


@app.route('/api/reportes', methods=['GET'])
@jwt_required()
def obtener_reportes():
    fecha_inicio = request.args.get('fecha_inicio')
    fecha_fin = request.args.get('fecha_fin')
    cursor = mysql.connection.cursor()
    sql = "SELECT COUNT(*) AS cantidad_entregas, SUM(peso_kg) AS total_kg FROM entrega WHERE fecha BETWEEN %s AND %s"
    cursor.execute(sql, (fecha_inicio, fecha_fin))
    resumen = cursor.fetchone()
    sql = "SELECT m.nombre AS material, SUM(e.peso_kg) AS total_kg FROM entrega e INNER JOIN tipo_material m ON e.id_tipo = m.id_tipo WHERE e.fecha BETWEEN %s AND %s GROUP BY m.nombre ORDER BY m.nombre"
    cursor.execute(sql, (fecha_inicio, fecha_fin))
    materiales = cursor.fetchall()
    sql = "SELECT p.nombre AS punto, SUM(e.peso_kg) AS total_kg FROM entrega e INNER JOIN punto_acopio p ON e.id_punto = p.id_punto WHERE e.fecha BETWEEN %s AND %s GROUP BY p.nombre ORDER BY p.nombre"
    cursor.execute(sql, (fecha_inicio, fecha_fin))
    puntos = cursor.fetchall()
    sql = "SELECT estado, SUM(peso_kg) AS total_kg FROM entrega WHERE fecha BETWEEN %s AND %s GROUP BY estado ORDER BY estado"
    cursor.execute(sql, (fecha_inicio, fecha_fin))
    estados = cursor.fetchall()
    cursor.close()
    return jsonify({"resumen": resumen, "materiales": materiales, "puntos": puntos, "estados": estados}), 200


@app.route('/admin/usuarios')
def listar_usuarios():
    return render_template('admin/usuarios.html')


@app.route('/api/usuarios', methods=['GET'])
@jwt_required()
def obtener_usuarios():
    rol = get_jwt()
    if rol['rol'] != 'admin':
        return jsonify({"error": "No tienes permiso para consultar usuarios"}), 403
    cursor = mysql.connection.cursor()
    sql = "SELECT id_usuario AS id, nombre, email, rol FROM usuario ORDER BY id_usuario DESC"
    cursor.execute(sql)
    usuarios = cursor.fetchall()
    cursor.close()
    return jsonify({"items": usuarios}), 200


@app.route('/api/usuarios', methods=['POST'])
@jwt_required()
def registrar_usuario():
    datos_token = get_jwt()
    if datos_token['rol'] != 'admin':
        return jsonify({"error": "No tienes permiso para registrar usuarios"}), 403
    datos = request.get_json()
    nombre = datos.get('nombre')
    email = datos.get('email')
    password = datos.get('password')
    rol = datos.get('rol')

    if not nombre or not email or not password or not rol:
        return jsonify({"error": "Complete todos los campos"}), 400

    if rol not in ['admin', 'operador']:
        return jsonify({"error": "El rol seleccionado no es válido"}), 400

    cursor = mysql.connection.cursor()

    sql = "SELECT id_usuario FROM usuario WHERE email = %s"
    cursor.execute(sql, (email.strip(),))
    usuario = cursor.fetchone()

    if usuario:
        cursor.close()
        return jsonify({"error": "El correo electrónico ya está registrado"}), 400

    password_hash = generate_password_hash(password)

    sql = "INSERT INTO usuario (nombre, email, password_hash, rol)VALUES (%s, %s, %s, %s)"

    cursor.execute(sql, (
        nombre.strip(),
        email.strip(),
        password_hash,
        rol
    ))

    mysql.connection.commit()
    cursor.close()

    return jsonify({"mensaje": "Usuario registrado correctamente"}), 201


@app.route('/api/usuarios/<int:id_usuario>', methods=['PUT'])
@jwt_required()
def modificar_usuario(id_usuario):
    datos_token = get_jwt()
    if datos_token['rol'] != 'admin':
        return jsonify({"error": "No tienes permiso para modificar usuarios"}), 403
    datos = request.get_json()
    nombre = datos.get('nombre')
    email = datos.get('email')
    rol = datos.get('rol')
    password = datos.get('password')
    if not nombre or not email or not rol:
        return jsonify({"error": "Complete los campos obligatorios"}), 400
    if rol not in ['admin', 'operador']:
        return jsonify({"error": "El rol seleccionado no es válido"}), 400
    cursor = mysql.connection.cursor()
    sql = "SELECT id_usuario FROM usuario WHERE email = %s AND id_usuario != %s"
    cursor.execute(sql, (email.strip(), id_usuario))
    usuario = cursor.fetchone()
    if usuario:
        cursor.close()
        return jsonify({"error": "El correo electrónico ya pertenece a otro usuario"}), 400
    if password and password.strip() != "":
        password_hash = generate_password_hash(password)
        sql = "UPDATE usuario SET nombre = %s, email = %s, rol = %s, password_hash = %s WHERE id_usuario = %s"
        cursor.execute(sql, (
            nombre.strip(),
            email.strip(),
            rol,
            password_hash,
            id_usuario
        ))

    else:
        sql = "UPDATE usuario SET nombre = %s, email = %s, rol = %s WHERE id_usuario = %s"

        cursor.execute(sql, (
            nombre.strip(),
            email.strip(),
            rol,
            id_usuario
        ))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"mensaje": "Usuario modificado correctamente"}), 200

@app.route('/api/usuarios/<int:id_usuario>', methods=['DELETE'])
@jwt_required()
def eliminar_usuario(id_usuario):
    datos_token = get_jwt()
    if datos_token['rol'] != 'admin':
        return jsonify({"error": "No tienes permiso para eliminar usuarios"}), 403
    id_actual = get_jwt_identity()
    if str(id_usuario) == str(id_actual):
        return jsonify({"error": "No puedes eliminar tu propia cuenta"}), 400
    cursor = mysql.connection.cursor()
    sql = "SELECT id_entrega FROM entrega WHERE id_usuario = %s"
    cursor.execute(sql, (id_usuario,))
    entrega = cursor.fetchone()
    if entrega:
        cursor.close()
        return jsonify({"error": "No se puede eliminar el usuario porque tiene entregas registradas"}), 400
    sql = "SELECT id_retiro FROM retiro WHERE id_usuario = %s"
    cursor.execute(sql, (id_usuario,))
    retiro = cursor.fetchone()
    if retiro:
        cursor.close()
        return jsonify({"error": "No se puede eliminar el usuario porque tiene retiros registrados"}), 400
    sql = "DELETE FROM usuario WHERE id_usuario = %s"
    cursor.execute(sql, (id_usuario,))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"mensaje": "Usuario eliminado correctamente"}), 200


if __name__ == '__main__':
    app.run(debug=True)
