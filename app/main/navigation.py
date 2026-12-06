from __future__ import annotations

from dataclasses import dataclass

from flask import current_app, request, url_for

from app.modules import Entregas


@dataclass(frozen=True)
class NavigationItem:
    label: str
    endpoint: str
    icon: str
    roles: tuple[str, ...] = ("admin", "operador")


NAVIGATION_ITEMS = (
    NavigationItem("Inicio", "main.dashboard", "layout-dashboard"),
    NavigationItem("Puntos de acopio", "puntos.listar", "map-pin"),
    NavigationItem("Materiales", "materiales.listar", "recycle"),
    NavigationItem("Entregas", "entregas.listar", "clipboard-list"),
    NavigationItem("Retiros", "retiros.listar", "truck"),
    NavigationItem("Reportes", "reportes.index", "chart-column"),
    NavigationItem("Usuarios", "admin.usuarios", "users", ("admin",)),
    Entregas.listar
)


def build_navigation(role: str) -> list[dict[str, str | bool]]:
    items: list[dict[str, str | bool]] = []
    for item in NAVIGATION_ITEMS:
        if role not in item.roles:
            continue
        available = item.endpoint in current_app.view_functions
        items.append(
            {
                "label": item.label,
                "endpoint": item.endpoint,
                "icon": item.icon,
                "available": available,
                "href": url_for(item.endpoint) if available else "",
                "active": request.endpoint == item.endpoint,
            }
        )
    return items
