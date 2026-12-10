
let graficoMateriales = null;
let graficoEstados = null;

document.addEventListener("DOMContentLoaded", function() {

    let botonConsultar = document.getElementById("btnConsultar");

    if (botonConsultar) {
        botonConsultar.addEventListener("click", function() {
            consultarReportes();
        });
    }

    
    let fechaActual = new Date();
    let fechaFin = fechaActual.toISOString().split("T")[0];

    let fechaMes = new Date();
    fechaMes.setDate(1);
    let fechaInicio = fechaMes.toISOString().split("T")[0];

    document.getElementById("fechaInicio").value = fechaInicio;
    document.getElementById("fechaFin").value = fechaFin;

    consultarReportes();
});


function consultarReportes() {

    let fechaInicio = document.getElementById("fechaInicio").value;
    let fechaFin = document.getElementById("fechaFin").value;

    if (fechaInicio === "" || fechaFin === "") {
        alert("Seleccione ambas fechas");
        return;
    }

    if (fechaInicio > fechaFin) {
        alert("La fecha inicial no puede ser mayor que la fecha final");
        return;
    }

    let tokenReporte = localStorage.getItem("access_token");

    fetch("/api/reportes?fecha_inicio=" + fechaInicio + "&fecha_fin=" + fechaFin, {
        method: "GET",
        headers: {
            "Authorization": "Bearer " + tokenReporte
        }
    })
    .then(response => response.json())
    .then(data => {

        if (data.error) {
            alert(data.error);
            return;
        }

        mostrarResumen(data.resumen);
        mostrarMateriales(data.materiales);
        mostrarPuntos(data.puntos);
        mostrarEstados(data.estados);

        crearGraficoMateriales(data.materiales);
        crearGraficoEstados(data.estados);

    })
    .catch(error => {
        console.log(error);
        alert("Ocurrió un error al consultar los reportes");
    });
}



function mostrarResumen(resumen) {

    let totalKg = document.getElementById("totalKg");
    let cantidadEntregas = document.getElementById("cantidadEntregas");

    let peso = resumen.total_kg || 0;

    totalKg.textContent = Number(peso).toFixed(2) + " kg";
    cantidadEntregas.textContent = resumen.cantidad_entregas;
}



function mostrarMateriales(materiales) {

    let tabla = document.getElementById("tablaMateriales");

    tabla.innerHTML = "";

    if (materiales.length === 0) {
        tabla.innerHTML = `
            <tr>
                <td colspan="2" class="text-center">
                    No existen registros en este periodo
                </td>
            </tr>
        `;
        return;
    }

    for (let i = 0; i < materiales.length; i++) {

        let fila = tabla.insertRow();

        fila.insertCell().textContent = materiales[i].material;
        fila.insertCell().textContent =
            Number(materiales[i].total_kg).toFixed(2) + " kg";
    }
}



function mostrarPuntos(puntos) {

    let tabla = document.getElementById("tablaPuntos");

    tabla.innerHTML = "";

    if (puntos.length === 0) {
        tabla.innerHTML = `
            <tr>
                <td colspan="2" class="text-center">
                    No existen registros en este periodo
                </td>
            </tr>
        `;
        return;
    }

    for (let i = 0; i < puntos.length; i++) {

        let fila = tabla.insertRow();

        fila.insertCell().textContent = puntos[i].punto;
        fila.insertCell().textContent =
            Number(puntos[i].total_kg).toFixed(2) + " kg";
    }
}



function mostrarEstados(estados) {

    let tabla = document.getElementById("tablaEstados");

    tabla.innerHTML = "";

    if (estados.length === 0) {
        tabla.innerHTML = `
            <tr>
                <td colspan="2" class="text-center">
                    No existen registros en este periodo
                </td>
            </tr>
        `;
        return;
    }

    for (let i = 0; i < estados.length; i++) {

        let fila = tabla.insertRow();

        fila.insertCell().textContent = estados[i].estado;
        fila.insertCell().textContent =
            Number(estados[i].total_kg).toFixed(2) + " kg";
    }
}



function crearGraficoMateriales(materiales) {
    let etiquetas = [];
    let cantidades = [];
    for (let i = 0; i < materiales.length; i++) {
        etiquetas.push(materiales[i].material);
        cantidades.push(Number(materiales[i].total_kg));
    }
    let contexto = document.getElementById("graficoMateriales");
    if (graficoMateriales !== null) {
        graficoMateriales.destroy();
    }
    graficoMateriales = new Chart(contexto, {
        type: "bar",
        data: {
            labels: etiquetas,
            datasets: [{
                label: "Kilogramos recolectados",
                data: cantidades,
                backgroundColor: [
                    "#3b82f6",
                    "#22c55e",
                    "#f59e0b",
                    "#8b5cf6"
                ]
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}



function crearGraficoEstados(estados) {

    let etiquetas = [];
    let cantidades = [];

    for (let i = 0; i < estados.length; i++) {
        etiquetas.push(estados[i].estado);
        cantidades.push(Number(estados[i].total_kg));
    }

    let contexto = document.getElementById("graficoEstados");

    if (graficoEstados !== null) {
        graficoEstados.destroy();
    }

    graficoEstados = new Chart(contexto, {
        type: "pie",
        data: {
            labels: etiquetas,
            datasets: [{
                data: cantidades,
                backgroundColor: [
                    "#22c55e",
                    "#f59e0b"
                ]
            }]
        },
        options: {
            responsive: true
        }
    });
}
