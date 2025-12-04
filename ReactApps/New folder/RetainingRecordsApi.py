from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Optional
from datetime import datetime
from .RetainingDatabases import RetainingDesignRecordInput, RetainingDesignRecordOutput
from .RetainingClasses import RetainingRecordOutput
from .database import get_db

router = APIRouter()

@router.get('/retaining_records', response_model=list[RetainingRecordOutput])
def get_retaining_records(start: Optional[datetime] = None, end: Optional[datetime] = None, db: Session = Depends(get_db)):
    query = db.query(RetainingDesignRecordInput, RetainingDesignRecordOutput).join(
        RetainingDesignRecordOutput, RetainingDesignRecordInput.id == RetainingDesignRecordOutput.input_id
    )
    if start:
        query = query.filter(RetainingDesignRecordInput.created_at >= start)
    if end:
        query = query.filter(RetainingDesignRecordOutput.created_at <= end)
    results = []
    for input_row, output_row in query.order_by(RetainingDesignRecordInput.created_at.desc()).all():
        results.append(RetainingRecordOutput(
            id=input_row.id,
            height=input_row.height,
            length=input_row.length,
            thickness=input_row.thickness,
            material=input_row.material,
            surcharge=input_row.surcharge,
            moment=output_row.moment,
            shear=output_row.shear,
            sliding=output_row.sliding,
            bearing=output_row.bearing,
            reinforcement=output_row.reinforcement,
            created_at=input_row.created_at
        ))
    return results 