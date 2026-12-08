
document.addEventListener("DOMContentLoaded", function () {

    cargarEntregas();

    cargarPuntosEntrega();
    cargarMaterialesEntrega();

    let formulario = document.getElementById("formEntrega");

    if (formulario) {
        formulario.addEventListener("submit", function (evento) {
            evento.preventDefault();
            registrarEntrega();
        });
    }

    let buscar = document.getElementById("buscarEntrega");
    let estado = document.getElementById("filtroEstado");
    let fecha = document.getElementById("filtroFecha");

    if (buscar) {
        buscar.addEventListener("keyup", function () {
            cargarEntregas();
        });
    }

    if (estado) {
        estado.addEventListener("change", function () {
            cargarEntregas();
        });
    }

    if (fecha) {
        fecha.addEventListener("change", function () {
            cargarEntregas();
        });
    }

});




function cargarEntregas() {

    fetch("/api/entregas", {
        method: "GET",
        headers: {
            "Authorization": "Bearer " + localStorage.getItem("access_token")
        }
    })
    .then(response => response.json())
    .then(data => {

        let tabla = document.getElementById("tablaEntregas");

        if (!tabla) {
            return;
        }

        tabla.innerHTML = "";

        let buscar = document.getElementById("buscarEntrega");
        let estado = document.getElementById("filtroEstado");
        let fecha = document.getElementById("filtroFecha");

        let texto = buscar ? buscar.value.toLowerCase() : "";
        let estadoSeleccionado = estado ? estado.value : "";
        let fechaSeleccionada = fecha ? fecha.value : "";

        let encontrados = 0;

        for (let i = 0; i < data.length; i++) {

            let responsable = data[i].responsable.toLowerCase();
            let punto = data[i].punto.toLowerCase();
            let material = data[i].material.toLowerCase();

            let coincideTexto =
                responsable.includes(texto) ||
                punto.includes(texto) ||
                material.includes(texto);

            let coincideEstado =
                estadoSeleccionado === "" ||
                data[i].estado === estadoSeleccionado;

            let coincideFecha =
                fechaSeleccionada === "" ||
                data[i].fecha === fechaSeleccionada;

            if (coincideTexto && coincideEstado && coincideFecha) {

                let fila = tabla.insertRow();

                fila.insertCell().textContent = data[i].id_entrega;
                fila.insertCell().textContent = data[i].fecha;
                fila.insertCell().textContent = data[i].responsable;
                fila.insertCell().textContent = data[i].punto;
                fila.insertCell().textContent = data[i].material;
                fila.insertCell().textContent = data[i].peso_kg;

                let celdaEstado = fila.insertCell();

                if (data[i].estado === "almacenado") {
                    celdaEstado.innerHTML =
                        '<span class="badge bg-success">Almacenado</span>';
                } else {
                    celdaEstado.innerHTML =
                        '<span class="badge bg-secondary">Retirado</span>';
                }

                encontrados++;

            }

        }

        if (encontrados === 0) {
            tabla.innerHTML = `
                <tr>
                    <td colspan="7" class="text-center">
                        No se encontraron entregas.
                    </td>
                </tr>
            `;
        }

    })
    .catch(error => console.log(error));

}



function cargarPuntosEntrega() {

    fetch("/api/puntos", {
        method: "GET",
        headers: {
            "Authorization": "Bearer " + localStorage.getItem("access_token")
        }
    })
    .then(response => response.json())
    .then(data => {

        let selector = document.getElementById("id_punto");

        if (!selector) {
            return;
        }

        for (let i = 0; i < data.length; i++) {

            let opcion = document.createElement("option");

            opcion.value = data[i].id_punto;
            opcion.textContent = data[i].nombre;

            selector.appendChild(opcion);
        }
    })
    .catch(error => console.log(error));
}

function cargarMaterialesEntrega() {

    fetch("/api/materiales", {
        method: "GET",
        headers: {
            "Authorization": "Bearer " + localStorage.getItem("access_token")
        }
    })
    .then(response => response.json())
    .then(data => {
        let selector = document.getElementById("id_tipo");

        if (!selector) {
            return;
        }
        for (let i = 0; i < data.length; i++) {

            let opcion = document.createElement("option");

            opcion.value = data[i].id_tipo;
            opcion.textContent = data[i].nombre;

            selector.appendChild(opcion);
        }
    })
    .catch(error => console.log(error));
}



function registrarEntrega() {

    let responsable = document.getElementById("responsable").value;
    let fecha = document.getElementById("fecha").value;
    let peso_kg = document.getElementById("peso_kg").value;
    let id_punto = document.getElementById("id_punto").value;
    let id_tipo = document.getElementById("id_tipo").value;

    let datos = {
        responsable: responsable,
        fecha: fecha,
        peso_kg: peso_kg,
        id_punto: id_punto,
        id_tipo: id_tipo
    };

    fetch("/api/entregas", {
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
            window.location.href = "/entregas";
        }

    })
    .catch(error => console.log(error));

}

