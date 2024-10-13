from src.core.cobros.models.cobro import Cobro
from datetime import datetime
from src.core.database import db

def crear_cobros_iniciales():
    # Crear algunos cobros para los usuarios creados
    for i in range(1, 10):
        cobro = Cobro(
            fecha_pago=datetime.now(),
            medio_pago="EFECTIVO" if i % 2 == 0 else "TARJETA_CREDITO",
            monto=1000 * i,
            observaciones=f"Cobro número {i}",
            recibido_por_id=1 if i % 2 == 0 else 2,
            amazona_id=1 if i % 2 == 0 else 2
        )
        db.session.add(cobro)

    # Confirmar los cambios en la base de datos
    db.session.commit()
    print("Datos iniciales cargados exitosamente, incluyendo cobros.")