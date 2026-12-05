(() => {
  const token = document.querySelector('meta[name="api-access-token"]')?.content;
  const tableBody = document.getElementById("users-table-body");
  const feedback = document.getElementById("user-feedback");

  if (!tableBody || !feedback) {
    return;
  }

  const showFeedback = (message, isError = false) => {
    feedback.textContent = message;
    feedback.classList.remove("visually-hidden", "text-danger", "text-success");
    feedback.classList.add(isError ? "text-danger" : "text-success");
  };

  const request = async (url, options = {}) => {
    const response = await fetch(url, {
      ...options,
      credentials: "omit",
      headers: {
        Authorization: `Bearer ${token}`,
        ...(options.headers || {}),
      },
    });
    const body = await response.json();
    if (!response.ok) {
      if (response.status === 401) {
        window.location.assign("/login");
      }
      throw new Error(body.error?.message || "No se pudo completar la solicitud.");
    }
    return body;
  };

  const renderUsers = (users) => {
    tableBody.replaceChildren();
    if (users.length === 0) {
      const row = tableBody.insertRow();
      const cell = row.insertCell();
      cell.colSpan = 4;
      cell.className = "text-center py-4";
      cell.textContent = "No hay usuarios registrados.";
      return;
    }

    users.forEach((user) => {
      const row = tableBody.insertRow();
      row.insertCell().textContent = user.nombre;
      row.insertCell().textContent = user.email;

      const roleCell = row.insertCell();
      const roleSelect = document.createElement("select");
      roleSelect.className = "form-select form-select-sm";
      roleSelect.setAttribute("aria-label", `Rol de ${user.nombre}`);
      ["admin", "operador"].forEach((role) => {
        const option = document.createElement("option");
        option.value = role;
        option.textContent = role;
        option.selected = role === user.rol;
        roleSelect.append(option);
      });
      roleCell.append(roleSelect);

      const actionCell = row.insertCell();
      const saveButton = document.createElement("button");
      saveButton.type = "button";
      saveButton.className = "btn btn-sm btn-outline-success";
      saveButton.textContent = "Guardar";
      saveButton.addEventListener("click", async () => {
        saveButton.disabled = true;
        try {
          const result = await request(`/api/v1/usuarios/${user.id}`, {
            method: "PUT",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ rol: roleSelect.value }),
          });
          user.rol = result.user.rol;
          showFeedback(`Rol actualizado para ${user.nombre}.`);
        } catch (error) {
          showFeedback(error.message, true);
        } finally {
          saveButton.disabled = false;
        }
      });
      actionCell.append(saveButton);
    });

    if (window.lucide) {
      window.lucide.createIcons();
    }
  };

  const loadUsers = async () => {
    if (!token) {
      showFeedback("No se pudo obtener la autenticación para cargar usuarios.", true);
      return;
    }
    try {
      const result = await request("/api/v1/usuarios");
      renderUsers(result.items);
    } catch (error) {
      tableBody.replaceChildren();
      showFeedback(error.message, true);
    }
  };

  loadUsers();
})();
