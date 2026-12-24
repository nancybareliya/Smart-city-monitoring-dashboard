from pydantic import BaseModel, Field
from typing import Literal, Optional

Category = Literal["Roads", "Sanitation", "Water", "Streetlights", "Traffic", "Other"]
Status = Literal["Pending", "In Progress", "Resolved"]

class ReportCreate(BaseModel):
    title: str = Field(min_length=3, max_length=120)
    description: str = Field(min_length=5, max_length=1000)
    category: Category
    location: str = Field(min_length=2, max_length=120)
    city: str = Field(default="Gwalior", min_length=2, max_length=100)

class ReportUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=3, max_length=120)
    description: Optional[str] = Field(default=None, min_length=5, max_length=1000)
    category: Optional[Category] = None
    location: Optional[str] = Field(default=None, min_length=2, max_length=120)
    city: Optional[str] = Field(default=None, min_length=2, max_length=100)
    status: Optional[Status] = None

class CityCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
