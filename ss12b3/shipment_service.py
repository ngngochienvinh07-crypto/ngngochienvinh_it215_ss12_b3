from sqlalchemy.orm import Session
from models import ShipmentModel
from schemas import ShipmentUpdate

def update_shipment_service(db: Session, shipment_id: int, shipment_update: ShipmentUpdate):
    shipment = db.query(ShipmentModel).filter(ShipmentModel.id == shipment_id).first()
    if shipment is None:
        return shipment
    for key, value in shipment_update.model_dump().items():
        setattr(shipment, key, value)
    db.commit()
    db.refresh(shipment)
    return shipment