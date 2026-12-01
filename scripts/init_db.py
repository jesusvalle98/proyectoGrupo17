import argparse
import sys

from app import create_app
from app.database import DatabaseSetupError, initialize_database


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Crea la base reciclaje y aplica el esquema y los datos semilla."
    )
    parser.add_argument(
        "--reset",
        action="store_true",
        help="Borra la base reciclaje existente antes de recrearla.",
    )
    arguments = parser.parse_args()

    app = create_app()
    try:
        initialize_database(
            app.config.get("DATABASE_URL"),
            reset=arguments.reset,
        )
    except DatabaseSetupError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print("Base reciclaje inicializada con esquema y datos semilla.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
