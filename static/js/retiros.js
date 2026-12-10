

document.addEventListener("DOMContentLoaded", function () {

    let tabla = document.getElementById("tablaEntregasDisponibles");

    if (tabla) {
        cargarEntregasDisponibles();
    }

    let formulario = document.getElementById("formRetiro");

    if (formulario) {
        formulario.addEventListener("submit", function (evento) {
            evento.preventDefault();
            registrarRetiro();
        });
    }

    let tablaRetiros = document.getElementById("tablaRetiros");

    if (tablaRetiros) {
        cargarRetiros();
    }

});



function cargarEntregasDisponibles() {

    fetch("/api/entregas-disponibles", {
        method: "GET",
        headers: {
            "Authorization": "Bearer " + localStorage.getItem("access_token")
        }
    })
    .then(response => response.json())
    .then(data => {

        let tabla = document.getElementById("tablaEntregasDisponibles");

        tabla.innerHTML = "";

        if (data.length === 0) {
            tabla.innerHTML = `
                <tr>
                    <td colspan="6" class="text-center">
                        No hay entregas almacenadas disponibles para retirar.
                    </td>
                </tr>
            `;
            return;
        }

        for (let i = 0; i < data.length; i++) {

            let fila = tabla.insertRow();

            let celdaSeleccionar = fila.insertCell();

            let casilla = document.createElement("input");
            casilla.type = "checkbox";
            casilla.className = "form-check-input";
            casilla.value = data[i].id_entrega;
            casilla.name = "entregas";
            celdaSeleccionar.appendChild(casilla);
            fila.insertCell().textContent = data[i].id_entrega;
            fila.insertCell().textContent = data[i].fecha;
            fila.insertCell().textContent = data[i].punto;
            fila.insertCell().textContent = data[i].material;
            fila.insertCell().textContent = data[i].peso_kg;
        }
    })
    .catch(error => console.log(error));
}


function registrarRetiro() {

    let fecha = document.getElementById("fecha_retiro").value;
    let destino = document.getElementById("destino").value;
    let casillas = document.getElementsByName("entregas");
    let entregasSeleccionadas = [];
    for (let i = 0; i < casillas.length; i++) {

        if (casillas[i].checked) {
            entregasSeleccionadas.push(casillas[i].value);
        }
    }
    if (entregasSeleccionadas.length === 0) {
        alert("Seleccione al menos una entrega para retirar");
        return;
    }

    let datos = {
        fecha_retiro: fecha,
        destino: destino,
        entregas: entregasSeleccionadas
    };

    fetch("/api/retiros", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + localStorage.getItem("access_token")
        },
        body: JSON.stringify(datos)
    })
    .then(response => response.json())
    .then(data => {

        if (data.error) {
            alert(data.error);
        } else {
            alert(data.mensaje);
            window.location.href = "/retiros";
        }
    })
    .catch(error => console.log(error));
}


function cargarRetiros() {

    fetch("/api/retiros", {
        method: "GET",
        headers: {
            "Authorization": "Bearer " + localStorage.getItem("access_token")
        }
    })
    .then(response => response.json())
    .then(data => {

        let tabla = document.getElementById("tablaRetiros");

        tabla.innerHTML = "";

        if (data.length === 0) {
            tabla.innerHTML = `
                <tr>
                    <td colspan="6" class="text-center">
                        No hay retiros registrados.
                    </td>
                </tr>
            `;
            return;
        }
        for (let i = 0; i < data.length; i++) {
            let fila = tabla.insertRow();
            fila.insertCell().textContent = data[i].id_retiro;
            fila.insertCell().textContent = data[i].fecha_retiro;
            fila.insertCell().textContent = data[i].destino;
            fila.insertCell().textContent = data[i].responsable;
            fila.insertCell().textContent = data[i].cantidad_entregas;
            fila.insertCell().textContent = data[i].peso_total;
        }
    })
    .catch(error => console.log(error));
}

