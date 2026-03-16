from pydantic import BaseModel, Field
from typing import Literal

class IntelData(BaseModel):
    """
    Acts as Model for all Intel documents
    """
    timestamp: str = Field(..., description=f'The moment when the signal has been collected')
    signal_id: str = Field(..., description=f'The signal id')
    entity_id: str = Field(..., description=f'The entity id')
    reported_lat: float = Field(..., description=f'Coordinates - lat - Width')
    reported_lon: float = Field(..., description=f'Coordinates - lon - Length')
    signal_type: Literal['SIGINT', 'VISINT', 'HUMINT'] = Field(..., description=f'The type of the signal')
    priority_level: int = Field(gt=0, lt=6, description=f'')

class AttackData(BaseModel):
    """
    Acts as Model for all Attack documents
    """
    timestamp: str = Field(..., description=f'The moment when the attack was made')
    attack_id: str = Field(..., description=f'The attack id')
    entity_id: str = Field(..., description=f'The entity id')
    weapon_type: str = Field(..., description=f'The type of the weapon thas has been used for commiting the attack')

class DamageData(BaseModel):
    """
    Acts as Model for all Damage documents
    """
    timestamp: str = Field(..., description=f'The moment when the evaluation has been made')
    attack_id: str = Field(..., description=f'The attack id')
    entity_id: str = Field(..., description=f'The entity id')
    result: str = Field(..., description=f'The status of the attack')
