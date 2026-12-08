from typing import Optional
from pydantic import BaseModel

class CurrentWeatherUnitsDTO(BaseModel):
    time: str
    interval: str
    temperature: str
    windspeed: str
    winddirection: str
    is_day: str
    weathercode: str

class CurrentWeatherDTO(BaseModel):
    time: str
    interval: int
    temperature: float
    windspeed: float
    winddirection: int
    is_day: int
    weathercode: int

class WeatherResponseDTO(BaseModel):
    latitude: float
    longitude: float
    generationtime_ms: float
    utc_offset_seconds: int
    timezone: str
    timezone_abbreviation: str
    elevation: float
    current_weather_units: CurrentWeatherUnitsDTO
    current_weather: CurrentWeatherDTO


class UserResumenDTO(BaseModel):
    id: str
    nombre: str
    email: str
    role: str

    model_config = {'from_attributes': True}


class NewCircuitoDTO(BaseModel):
    nombre: str
    ubicacion: str
    tipo_circuito: str
    longitud: float
    drs: int

    model_config = {
        'extra': 'forbid'
    }

class EditCircuitoDTO(BaseModel):
    nombre: Optional[str] = None
    ubicacion: Optional[str] = None
    tipo_circuito: Optional[str] = None
    longitud: Optional[float] = None
    drs: Optional[int] = None

    model_config = {
        'extra': 'forbid'
    }


class CircuitoDTO(BaseModel):
    id: int
    nombre: str
    ubicacion: str
    tipo_circuito: str
    longitud: float
    drs: int
    imagen: Optional[str] = None
    user: UserResumenDTO
    weather: Optional[WeatherResponseDTO] = None

    model_config = {'from_attributes': True}