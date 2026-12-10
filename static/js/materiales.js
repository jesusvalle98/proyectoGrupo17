
document.addEventListener("DOMContentLoaded", function () {

    listarMateriales();

    let formulario = document.getElementById("formMaterial");

    if (formulario) {
        formulario.addEventListener("submit", function (evento) {
            evento.preventDefault();
            registrarMaterial();
        });
    }

    let formularioEditar = document.getElementById("formEditarMaterial");

    if (formularioEditar) {
        cargarMaterial();

        formularioEditar.addEventListener("submit", function (evento) {
            evento.preventDefault();
            modificarMaterial();
        });
    }

});

function listarMateriales() {

    let tabla = document.getElementById("tablaMateriales");

    if (!tabla) {
        return;
    }

    fetch("/api/materiales", {
        headers: {
            "Authorization": "Bearer " + localStorage.getItem("access_token")
        }
    })
    .then(response => response.json())
    .then(data => {

        tabla.innerHTML = "";

        if (data.error) {
            alert(data.error);
            return;
        }

        for (let i = 0; i < data.length; i++) {

            let fila = tabla.insertRow();

            fila.insertCell().textContent = data[i].id_tipo;
            fila.insertCell().textContent = data[i].nombre;

            let celda = fila.insertCell();

            let modificar = document.createElement("button");
            modificar.textContent = "Editar";
            modificar.className = "btn btn-sm btn-outline-success";

            modificar.onclick = function () {
                window.location.href = "/materiales/editar/" + data[i].id_tipo;
            }
            celda.appendChild(modificar);

            let eliminar = document.createElement("button");
            eliminar.textContent = "Eliminar";
            eliminar.className = "btn btn-sm btn-outline-danger ms-2";
            eliminar.onclick = function() {
                eliminarMaterial(data[i].id_tipo);
            };

            celda.appendChild(eliminar);
        }

        if (data.length === 0) {
            let fila = tabla.insertRow();
            let celda = fila.insertCell();

            celda.colSpan = 3;
            celda.textContent = "No hay materiales registrados.";
            celda.className = "text-center text-secondary py-5";
        }

    })
    .catch(error => {
        console.log(error);
        alert("Error al cargar los materiales");
    });

}

function cargarMaterial() {

    let id = document.getElementById("id_tipo").value;

    fetch("/api/materiales/" + id, {
        headers: {
            "Authorization": "Bearer " + localStorage.getItem("access_token")
        }
    })
    .then(response => response.json())
    .then(data => {

        if (data.error) {
            alert(data.error);
            window.location.href = "/materiales";
        } else {
            document.getElementById("nombre").value = data.nombre;
        }

    })
    .catch(error => {
        console.log(error);
        alert("Error al cargar los datos del material");
    });

}


function registrarMaterial() {

    let nombre = document.getElementById("nombre").value;

    if (nombre.trim() == "") {
        alert("Ingrese el nombre del material");
        return;
    }

    let material = {
        nombre: nombre
    };

    fetch("/api/materiales", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + localStorage.getItem("access_token")
        },
        body: JSON.stringify(material)
    })
    .then(response => response.json())
    .then(data => {

        if (data.error) {
            alert(data.error);
        } else {
            alert(data.mensaje);
            window.location.href = "/materiales";
        }

    })
    .catch(error => {
        console.log(error);
        alert("Error de conexión con el servidor");
    });

}

function modificarMaterial() {

    let id = document.getElementById("id_tipo").value;
    let nombre = document.getElementById("nombre").value;

    if (nombre.trim() == "") {
        alert("Ingrese el nombre del material");
        return;
    }

    let material = {
        nombre: nombre
    };
    fetch("/api/materiales/" + id, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + localStorage.getItem("access_token")
        },
        body: JSON.stringify(material)
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            alert(data.error);
        } else {
            alert(data.mensaje);
            window.location.href = "/materiales";
        }
    })
    .catch(error => {
        console.log(error);
        alert("Error al modificar el material");
    });
}

function eliminarMaterial(id) {
    let confirmar = confirm("¿Está seguro de eliminar este material?");
    if (confirmar) {

        fetch("/api/materiales/" + id, {
            method: "DELETE",
            headers: {
                "Authorization": "Bearer " + localStorage.getItem("access_token")
            }
        })
        .then(response => response.json())
        .then(data => {

            if (data.error) {
                alert(data.error);
            } else {
                alert(data.mensaje);
                listarMateriales();
            }
        })
        .catch(error => {
            console.log(error);
            alert("Error al eliminar el material");
        });
    }
}