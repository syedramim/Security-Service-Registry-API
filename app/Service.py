from pydantic import BaseModel
from enum import Enum

class Environment(str, Enum):
    DEV = 'development'
    STAGING = 'staging'
    PROD = 'Production'

class Criticality(str, Enum):
    LOW = 'low'
    MEDIUM = 'medium'
    HIGH = 'high'

class Service(BaseModel):
    id: int
    name: str
    owner_team: str
    repo_url: str
    environment: Environment
    criticality: Criticality