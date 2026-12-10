document.addEventListener("DOMContentLoaded", function () {
  let formulario = document.getElementById("formPunto");

  if (formulario) {
    formulario.addEventListener("submit", function (evento) {
      evento.preventDefault();
      registrarPunto();
    });
  }

  let formularioEditar = document.getElementById("formEditarPunto");

  if (formularioEditar) {
    cargarPunto();

    formularioEditar.addEventListener("submit", function (evento) {
      evento.preventDefault();
      modificarPunto();
    });
  }
});

function registrarPunto() {
  let nombre = document.getElementById("nombre").value;
  let direccion = document.getElementById("direccion").value;

  if (nombre.trim() == "" || direccion.trim() == "") {
    alert("Complete todos los campos");
    return;
  }

  let punto = {
    nombre: nombre,
    direccion: direccion,
  };

  fetch("/api/puntos", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: "Bearer " + localStorage.getItem("access_token"),
    },
    body: JSON.stringify(punto),
  })
    .then((response) => response.json())
    .then((data) => {
      if (data.error) {
        alert(data.error);
      } else {
        alert(data.mensaje);

        document.getElementById("nombre").value = "";
        document.getElementById("direccion").value = "";

        window.location.href = "/puntos_acopio";
      }

      console.log(data);
    })
    .catch((error) => {
      console.log(error);
      alert("Error de conexión con el servidor");
    });
}

function cargarPunto() {
  let id = document.getElementById("id_punto").value;

  fetch("/api/puntos/" + id, {
    headers: {
      Authorization: "Bearer " + localStorage.getItem("access_token"),
    },
  })
    .then((response) => response.json())
    .then((data) => {
      if (data.error) {
        alert(data.error);
        window.location.href = "/puntos";
      } else {
        document.getElementById("nombre").value = data.nombre;
        document.getElementById("direccion").value = data.direccion;
      }
    })
    .catch((error) => {
      console.log(error);
      alert("Error al cargar los datos del punto");
    });
}


function modificarPunto() {
    let id = document.getElementById("id_punto").value;
    let nombre = document.getElementById("nombre").value;
    let direccion = document.getElementById("direccion").value;

    if (nombre.trim() == "" || direccion.trim() == "") {
        alert("Complete todos los campos");
        return;
    }

    let punto = {
        nombre: nombre,
        direccion: direccion
    };

    fetch("/api/puntos/" + id, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + localStorage.getItem("access_token")
        },
        body: JSON.stringify(punto)
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            alert(data.error);
        } else {
            alert(data.mensaje);
            window.location.href = "/puntos_acopio";
        }
    })
    .catch(error => {
        console.log(error);
        alert("Error al modificar el punto de acopio");
    });
}

function eliminarPunto(id) {

    let confirmar = confirm("¿Está seguro de eliminar este punto de acopio?");

    if (confirmar) {

        fetch("/api/puntos/" + id, {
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
                listarPuntos();
            }
        })
        .catch(error => {
            console.log(error);
            alert("Error al eliminar el punto de acopio");
        });
    }
}