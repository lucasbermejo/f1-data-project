import logging
from flask import Blueprint, jsonify, request
from pydantic import ValidationError

import httpx
from aiocache import cached, Cache
from aiocache.serializers import JsonSerializer

from database import db
from models.circuito import Circuito
from models.user import User
from dtos.circuito_dtos import NewCircuitoDTO, EditCircuitoDTO, CircuitoDTO

logger = logging.getLogger(__name__)

api_v1_bp = Blueprint('api_v1', __name__)

@cached(ttl=600, cache=Cache.MEMORY, serializer=JsonSerializer())
async def get_weather_data():
    url = "https://api.open-meteo.com/v1/forecast?latitude=40.4165&longitude=-3.7026&current_weather=true"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        if response.status_code == 200:
            return response.json()

    return None


@api_v1_bp.get('/', strict_slashes=False)
def get_all_circuitos():
    logger.info("Petición GET para obtener todos los circuitos.")
    circuitos = Circuito.query.all()
    resultado = [CircuitoDTO.model_validate(c).model_dump() for c in circuitos]
    return jsonify(resultado), 200


@api_v1_bp.get('/<int:circuito_id>')
async def get_circuito(circuito_id):
    logger.info(f"Petición GET para el circuito ID: {circuito_id}")
    circuito = Circuito.query.get(circuito_id)
    if circuito is None:
        logger.warning(f"Fallo en GET: Circuito con ID {circuito_id} no encontrado.")
        return jsonify({"error": "Circuito no encontrado"}), 404
    
    circuito.weather = await get_weather_data()
    return jsonify(CircuitoDTO.model_validate(circuito).model_dump()), 200


@api_v1_bp.post('/',strict_slashes=False)
def create_circuito():
    logger.info("Petición POST para crear un nuevo circuito.")
    body = request.get_json()
    try:
        dto = NewCircuitoDTO.model_validate(body)
        user = User.query.get(request.headers.get('X-User-Id'))
        if user is None:
            logger.warning("Fallo en POST: Usuario no encontrado.")
            return jsonify({"error": "Usuario no encontrado"}), 404

        nuevo = Circuito(
            nombre=dto.nombre,
            ubicacion=dto.ubicacion,
            tipo_circuito=dto.tipo_circuito,
            longitud=dto.longitud,
            drs=dto.drs,
            user_id=user.id
        )
        db.session.add(nuevo)
        db.session.commit()
        logger.info(f"Circuito '{nuevo.nombre}' creado exitosamente con ID {nuevo.id}.")
        return jsonify(CircuitoDTO.model_validate(nuevo).model_dump()), 201

    except ValidationError as e:
        logger.warning("Fallo en POST: Datos inválidos.")
        return jsonify(e.errors()), 400


@api_v1_bp.put('/<int:circuito_id>')
def update_circuito(circuito_id):
    logger.info(f"Petición PUT para actualizar circuito ID: {circuito_id}")
    body = request.get_json()
    circuito = Circuito.query.get(circuito_id)
    if circuito is None:
        logger.warning(f"Fallo en PUT: Circuito {circuito_id} no encontrado.")
        return jsonify({"error": "Circuito no encontrado"}), 404

    try:
        dto = EditCircuitoDTO.model_validate(body)
        campos_actualizados = dto.model_dump(exclude_unset=True)
        for field, value in campos_actualizados.items():
            setattr(circuito, field, value)

        db.session.commit()
        logger.info(f"Circuito ID {circuito_id} actualizado exitosamente.")
        return jsonify(CircuitoDTO.model_validate(circuito).model_dump()), 200

    except ValidationError as e:
        logger.warning(f"Fallo en PUT: Datos inválidos para el circuito {circuito_id}.")   
        return jsonify(e.errors()), 400


@api_v1_bp.delete('/<int:circuito_id>')
def delete_circuito(circuito_id):
    logger.info(f"Petición DELETE para circuito ID: {circuito_id}")
    circuito = Circuito.query.get(circuito_id)
    if circuito is None:
        logger.warning(f"Fallo en DELETE: Circuito {circuito_id} no encontrado.")
        return jsonify({"error": "Circuito no encontrado"}), 404
    db.session.delete(circuito)
    db.session.commit()
    logger.info(f"Circuito ID {circuito_id} eliminado.")
    return jsonify({"mensaje": f"Circuito {circuito_id} eliminado correctamente"}), 200