from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from shipment_service import update_shipment_service
from schemas import ShipmentUpdate

app = FastAPI()

@app.put('/shipments/{shipment_id}')
def update_shipment(shipment_id: int, shipment_update: ShipmentUpdate, db: Session = Depends(get_db)):
    shipment = update_shipment_service(db, shipment_id, shipment_update)
    if shipment is None:
        raise HTTPException(status_code=404, detail="Don giao hang khong ton tai")
    return {
        "message": "Cap nhat thanh cong!",
        "data": shipment
    }