from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="NewCircuito")


@_attrs_define
class NewCircuito:
    """
    Attributes:
        nombre (str):
        ubicacion (str):
        tipo_circuito (str):
        longitud (float):
        drs (int):
    """

    nombre: str
    ubicacion: str
    tipo_circuito: str
    longitud: float
    drs: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        nombre = self.nombre

        ubicacion = self.ubicacion

        tipo_circuito = self.tipo_circuito

        longitud = self.longitud

        drs = self.drs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "nombre": nombre,
                "ubicacion": ubicacion,
                "tipo_circuito": tipo_circuito,
                "longitud": longitud,
                "drs": drs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        nombre = d.pop("nombre")

        ubicacion = d.pop("ubicacion")

        tipo_circuito = d.pop("tipo_circuito")

        longitud = d.pop("longitud")

        drs = d.pop("drs")

        new_circuito = cls(
            nombre=nombre,
            ubicacion=ubicacion,
            tipo_circuito=tipo_circuito,
            longitud=longitud,
            drs=drs,
        )

        new_circuito.additional_properties = d
        return new_circuito

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
