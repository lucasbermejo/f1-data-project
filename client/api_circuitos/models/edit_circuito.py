from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EditCircuito")


@_attrs_define
class EditCircuito:
    """
    Attributes:
        nombre (str | Unset):
        ubicacion (str | Unset):
        tipo_circuito (str | Unset):
        longitud (float | Unset):
        drs (int | Unset):
    """

    nombre: str | Unset = UNSET
    ubicacion: str | Unset = UNSET
    tipo_circuito: str | Unset = UNSET
    longitud: float | Unset = UNSET
    drs: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        nombre = self.nombre

        ubicacion = self.ubicacion

        tipo_circuito = self.tipo_circuito

        longitud = self.longitud

        drs = self.drs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if nombre is not UNSET:
            field_dict["nombre"] = nombre
        if ubicacion is not UNSET:
            field_dict["ubicacion"] = ubicacion
        if tipo_circuito is not UNSET:
            field_dict["tipo_circuito"] = tipo_circuito
        if longitud is not UNSET:
            field_dict["longitud"] = longitud
        if drs is not UNSET:
            field_dict["drs"] = drs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        nombre = d.pop("nombre", UNSET)

        ubicacion = d.pop("ubicacion", UNSET)

        tipo_circuito = d.pop("tipo_circuito", UNSET)

        longitud = d.pop("longitud", UNSET)

        drs = d.pop("drs", UNSET)

        edit_circuito = cls(
            nombre=nombre,
            ubicacion=ubicacion,
            tipo_circuito=tipo_circuito,
            longitud=longitud,
            drs=drs,
        )

        edit_circuito.additional_properties = d
        return edit_circuito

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
