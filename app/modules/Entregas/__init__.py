#creacion de blueprint para entregas

from flask import Blueprint
bp = Blueprint (
    "entregas", 
    __name__,
    template_folder="templates",
    static_folder="static"

)

from app.modules.Entregas import routes