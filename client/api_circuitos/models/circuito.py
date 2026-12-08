from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.circuito_user import CircuitoUser


T = TypeVar("T", bound="Circuito")


@_attrs_define
class Circuito:
    """
    Attributes:
        id (int):  Example: 1.
        nombre (str):  Example: Circuito de Spa-Francorchamps.
        ubicacion (str):  Example: Bélgica.
        tipo_circuito (str):  Example: permanente.
        longitud (float):  Example: 7.004.
        drs (int):  Example: 2.
        imagen (str | Unset):  Example: spa.jpg.
        user (CircuitoUser | Unset):
    """

    id: int
    nombre: str
    ubicacion: str
    tipo_circuito: str
    longitud: float
    drs: int
    imagen: str | Unset = UNSET
    user: CircuitoUser | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        nombre = self.nombre

        ubicacion = self.ubicacion

        tipo_circuito = self.tipo_circuito

        longitud = self.longitud

        drs = self.drs

        imagen = self.imagen

        user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user, Unset):
            user = self.user.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "nombre": nombre,
                "ubicacion": ubicacion,
                "tipo_circuito": tipo_circuito,
                "longitud": longitud,
                "drs": drs,
            }
        )
        if imagen is not UNSET:
            field_dict["imagen"] = imagen
        if user is not UNSET:
            field_dict["user"] = user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.circuito_user import CircuitoUser

        d = dict(src_dict)
        id = d.pop("id")

        nombre = d.pop("nombre")

        ubicacion = d.pop("ubicacion")

        tipo_circuito = d.pop("tipo_circuito")

        longitud = d.pop("longitud")

        drs = d.pop("drs")

        imagen = d.pop("imagen", UNSET)

        _user = d.pop("user", UNSET)
        user: CircuitoUser | Unset
        if isinstance(_user, Unset):
            user = UNSET
        else:
            user = CircuitoUser.from_dict(_user)

        circuito = cls(
            id=id,
            nombre=nombre,
            ubicacion=ubicacion,
            tipo_circuito=tipo_circuito,
            longitud=longitud,
            drs=drs,
            imagen=imagen,
            user=user,
        )

        circuito.additional_properties = d
        return circuito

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
