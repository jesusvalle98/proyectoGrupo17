document.addEventListener("DOMContentLoaded", function() {

    let formulario = document.getElementById("user-form");
    let botonCancelar = document.getElementById("btn-cancel-edit");

    cargarUsuarios();
    formulario.addEventListener("submit", function(evento) {
        evento.preventDefault();
        guardarUsuario();
    });
    botonCancelar.addEventListener("click", function() {
        limpiarFormulario();
    });

});


function obtenerToken() {
    return localStorage.getItem("access_token");
}


function mostrarMensaje(mensaje, error = false) {

    let feedback = document.getElementById("user-feedback");

    feedback.textContent = mensaje;
    feedback.classList.remove("visually-hidden", "text-danger", "text-success");

    if (error) {
        feedback.classList.add("text-danger");
    } else {
        feedback.classList.add("text-success");
    }
}



function cargarUsuarios() {

    fetch("/api/usuarios", {
        method: "GET",
        headers: {
            "Authorization": "Bearer " + obtenerToken()
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            throw new Error(data.error);
        }
        let tabla = document.getElementById("users-table-body");
        tabla.innerHTML = "";
        for (let i = 0; i < data.items.length; i++) {
            let usuario = data.items[i];
            let fila = tabla.insertRow();
            fila.insertCell().textContent = usuario.nombre;
            fila.insertCell().textContent = usuario.email;
            fila.insertCell().textContent = usuario.rol;
            let celdaAcciones = fila.insertCell();
            let botonEditar = document.createElement("button");
            botonEditar.textContent = "Editar";
            botonEditar.className = "btn btn-sm btn-outline-success me-2";
            botonEditar.onclick = function() {
                editarUsuario(usuario);
            };

            celdaAcciones.appendChild(botonEditar);

            // Botón eliminar
            let botonEliminar = document.createElement("button");

            botonEliminar.textContent = "Eliminar";
            botonEliminar.className = "btn btn-sm btn-outline-danger";

            botonEliminar.onclick = function() {
                eliminarUsuario(usuario.id);
            };

            celdaAcciones.appendChild(botonEliminar);
        }

    })
    .catch(error => {
        console.log(error);
        mostrarMensaje(error.message, true);
    });

}

function guardarUsuario() {

    let id = document.getElementById("user-id").value;
    let nombre = document.getElementById("user-name").value;
    let email = document.getElementById("user-email").value;
    let password = document.getElementById("user-password").value;
    let rol = document.getElementById("user-role").value;

    let datos = {
        nombre: nombre,
        email: email,
        password: password,
        rol: rol
    };

    let url = "/api/usuarios";
    let metodo = "POST";

    // Si existe un ID, se trata de una modificación
    if (id !== "") {
        url = "/api/usuarios/" + id;
        metodo = "PUT";
    }

    fetch(url, {
        method: metodo,
        headers: {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + obtenerToken()
        },
        body: JSON.stringify(datos)
    })
    .then(response => response.json().then(data => {

        if (!response.ok) {
            throw new Error(data.error || "No se pudo completar la operación");
        }

        return data;
    }))
    .then(data => {

        mostrarMensaje(data.mensaje);

        limpiarFormulario();
        cargarUsuarios();

    })
    .catch(error => {
        console.log(error);
        mostrarMensaje(error.message, true);
    });

}

function editarUsuario(usuario) {

    document.getElementById("user-id").value = usuario.id;
    document.getElementById("user-name").value = usuario.nombre;
    document.getElementById("user-email").value = usuario.email;
    document.getElementById("user-password").value = "";
    document.getElementById("user-role").value = usuario.rol;

    document.getElementById("form-title").textContent = "Modificar usuario";
    document.getElementById("btn-save-user").textContent = "Guardar cambios";
    document.getElementById("btn-cancel-edit").hidden = false;

    window.scrollTo(0, 0);
}

function eliminarUsuario(id) {

    if (!confirm("¿Está seguro de eliminar este usuario?")) {
        return;
    }

    fetch("/api/usuarios/" + id, {
        method: "DELETE",
        headers: {
            "Authorization": "Bearer " + obtenerToken()
        }
    })
    .then(response => response.json().then(data => {

        if (!response.ok) {
            throw new Error(data.error || "No se pudo eliminar el usuario");
        }

        return data;
    }))
    .then(data => {

        mostrarMensaje(data.mensaje);
        cargarUsuarios();

    })
    .catch(error => {
        console.log(error);
        mostrarMensaje(error.message, true);
    });

}

function limpiarFormulario() {

    document.getElementById("user-form").reset();

    document.getElementById("user-id").value = "";

    document.getElementById("form-title").textContent = "Registrar nuevo usuario";

    document.getElementById("btn-save-user").textContent = "Registrar usuario";

    document.getElementById("btn-cancel-edit").hidden = true;

}
