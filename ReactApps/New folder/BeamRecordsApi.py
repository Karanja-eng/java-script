from typing import Optional
from datetime import datetime
from .beamClasses import BeamRecordOutput
from .database import get_db
from sqlalchemy.orm import Session


from fastapi import Depends, APIRouter

router = APIRouter()

from .BeamDatabases import BeamDesignRecordInput,BeamDesignRecordOutput

@router.get("/beam_records", response_model=list[BeamRecordOutput])
def get_beam_records(start: Optional[datetime] = None, end: Optional[datetime] = None , db : Session = Depends(get_db)):
    #Join Input + Output
    query = db.query(BeamDesignRecordInput, BeamDesignRecordOutput).join(BeamDesignRecordOutput, BeamDesignRecordInput.id == BeamDesignRecordOutput.input_id)

    if start:
        query = query.filter(BeamDesignRecordInput.created_at >= start)
    if end :
        query = query.filter(BeamDesignRecordOutput.ceeated_at <= end)

    #Transform intp response schema

    results = []
    for input_row , output_row in query.order_by(BeamDesignRecordInput.created_at.desc()).all():
        results.append(BeamDesignRecordOutput(
            #Inputs
            id = input_row.id,
            Span = input_row.Span ,
            depth = input_row. depth,
            breadth = input_row. breadth,
            Fcu = input_row. Fcu,
            Fy = input_row.Fy , 
            fyv = input_row.Fyv ,
            cover = input_row.cover ,
            comp  = input_row.comp ,
            tens  = input_row.tens ,
            link  = input_row.link ,
            Gk  = input_row.Gk ,
            Qk = input_row.Qk ,

            #Outputs
            comp_num_bars = output_row.comp_num_bars ,
            comp_diameter= output_row.comp_diameter ,
            comp_area= output_row. comp_area,
            tens_num_bars= output_row. comp_num_bars,
            tens_diameter= output_row. comp_diameter,
            tens_area= output_row. comp_area,
            link_diameter= output_row. comp_diameter,
            link_spacing= output_row. link_spacing,
            link_value= output_row. link_value,
            
            created_at = input_row.created_t

        ))
    return results
