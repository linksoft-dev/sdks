from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.apps.vendas.pedido import pedido_pb2 as _pedido_pb2
from linksoft_sdk.pb.apps.vendas.rentcar.model import rentcar_model_pb2 as _rentcar_model_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CancelReservationRequest(_message.Message):
    __slots__ = ("id", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CancelReservationResponse(_message.Message):
    __slots__ = ("reservation",)
    RESERVATION_FIELD_NUMBER: _ClassVar[int]
    reservation: _rentcar_model_pb2.Reservation
    def __init__(self, reservation: _Optional[_Union[_rentcar_model_pb2.Reservation, _Mapping]] = ...) -> None: ...

class CompleteReservationRequest(_message.Message):
    __slots__ = ("id", "final_odometer", "final_fuel_level", "notes", "final_hour_meter")
    ID_FIELD_NUMBER: _ClassVar[int]
    FINAL_ODOMETER_FIELD_NUMBER: _ClassVar[int]
    FINAL_FUEL_LEVEL_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    FINAL_HOUR_METER_FIELD_NUMBER: _ClassVar[int]
    id: str
    final_odometer: int
    final_fuel_level: str
    notes: str
    final_hour_meter: float
    def __init__(self, id: _Optional[str] = ..., final_odometer: _Optional[int] = ..., final_fuel_level: _Optional[str] = ..., notes: _Optional[str] = ..., final_hour_meter: _Optional[float] = ...) -> None: ...

class CompleteReservationResponse(_message.Message):
    __slots__ = ("reservation",)
    RESERVATION_FIELD_NUMBER: _ClassVar[int]
    reservation: _rentcar_model_pb2.Reservation
    def __init__(self, reservation: _Optional[_Union[_rentcar_model_pb2.Reservation, _Mapping]] = ...) -> None: ...

class PrintContractRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class PrintContractResponse(_message.Message):
    __slots__ = ("data", "module")
    DATA_FIELD_NUMBER: _ClassVar[int]
    MODULE_FIELD_NUMBER: _ClassVar[int]
    data: str
    module: str
    def __init__(self, data: _Optional[str] = ..., module: _Optional[str] = ...) -> None: ...

class LinkContractRequest(_message.Message):
    __slots__ = ("id", "contract_id", "recurrence_type", "amount")
    ID_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_ID_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    id: str
    contract_id: str
    recurrence_type: _pedido_pb2.RecurrenceType
    amount: float
    def __init__(self, id: _Optional[str] = ..., contract_id: _Optional[str] = ..., recurrence_type: _Optional[_Union[_pedido_pb2.RecurrenceType, str]] = ..., amount: _Optional[float] = ...) -> None: ...

class LinkContractResponse(_message.Message):
    __slots__ = ("contract_id", "contract_number")
    CONTRACT_ID_FIELD_NUMBER: _ClassVar[int]
    CONTRACT_NUMBER_FIELD_NUMBER: _ClassVar[int]
    contract_id: str
    contract_number: str
    def __init__(self, contract_id: _Optional[str] = ..., contract_number: _Optional[str] = ...) -> None: ...

class AddExtraRequest(_message.Message):
    __slots__ = ("reservationId", "extra")
    RESERVATIONID_FIELD_NUMBER: _ClassVar[int]
    EXTRA_FIELD_NUMBER: _ClassVar[int]
    reservationId: str
    extra: _rentcar_model_pb2.Extra
    def __init__(self, reservationId: _Optional[str] = ..., extra: _Optional[_Union[_rentcar_model_pb2.Extra, _Mapping]] = ...) -> None: ...

class AddExtraResponse(_message.Message):
    __slots__ = ("reservation",)
    RESERVATION_FIELD_NUMBER: _ClassVar[int]
    reservation: _rentcar_model_pb2.Reservation
    def __init__(self, reservation: _Optional[_Union[_rentcar_model_pb2.Reservation, _Mapping]] = ...) -> None: ...

class RemoveExtraRequest(_message.Message):
    __slots__ = ("reservationId", "extraId")
    RESERVATIONID_FIELD_NUMBER: _ClassVar[int]
    EXTRAID_FIELD_NUMBER: _ClassVar[int]
    reservationId: str
    extraId: str
    def __init__(self, reservationId: _Optional[str] = ..., extraId: _Optional[str] = ...) -> None: ...

class RemoveExtraResponse(_message.Message):
    __slots__ = ("reservation",)
    RESERVATION_FIELD_NUMBER: _ClassVar[int]
    reservation: _rentcar_model_pb2.Reservation
    def __init__(self, reservation: _Optional[_Union[_rentcar_model_pb2.Reservation, _Mapping]] = ...) -> None: ...

class AddChargeRequest(_message.Message):
    __slots__ = ("reservationId", "charge")
    RESERVATIONID_FIELD_NUMBER: _ClassVar[int]
    CHARGE_FIELD_NUMBER: _ClassVar[int]
    reservationId: str
    charge: _rentcar_model_pb2.Charge
    def __init__(self, reservationId: _Optional[str] = ..., charge: _Optional[_Union[_rentcar_model_pb2.Charge, _Mapping]] = ...) -> None: ...

class AddChargeResponse(_message.Message):
    __slots__ = ("reservation",)
    RESERVATION_FIELD_NUMBER: _ClassVar[int]
    reservation: _rentcar_model_pb2.Reservation
    def __init__(self, reservation: _Optional[_Union[_rentcar_model_pb2.Reservation, _Mapping]] = ...) -> None: ...

class RemoveChargeRequest(_message.Message):
    __slots__ = ("reservationId", "chargeId")
    RESERVATIONID_FIELD_NUMBER: _ClassVar[int]
    CHARGEID_FIELD_NUMBER: _ClassVar[int]
    reservationId: str
    chargeId: str
    def __init__(self, reservationId: _Optional[str] = ..., chargeId: _Optional[str] = ...) -> None: ...

class RemoveChargeResponse(_message.Message):
    __slots__ = ("reservation",)
    RESERVATION_FIELD_NUMBER: _ClassVar[int]
    reservation: _rentcar_model_pb2.Reservation
    def __init__(self, reservation: _Optional[_Union[_rentcar_model_pb2.Reservation, _Mapping]] = ...) -> None: ...

class SyncWithHQRentalRequest(_message.Message):
    __slots__ = ("id", "hq_rental_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    HQ_RENTAL_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    hq_rental_id: str
    def __init__(self, id: _Optional[str] = ..., hq_rental_id: _Optional[str] = ...) -> None: ...

class SyncWithHQRentalResponse(_message.Message):
    __slots__ = ("reservation",)
    RESERVATION_FIELD_NUMBER: _ClassVar[int]
    reservation: _rentcar_model_pb2.Reservation
    def __init__(self, reservation: _Optional[_Union[_rentcar_model_pb2.Reservation, _Mapping]] = ...) -> None: ...

class SyncDefaultServicesRequest(_message.Message):
    __slots__ = ("org_id",)
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    def __init__(self, org_id: _Optional[str] = ...) -> None: ...

class SyncDefaultServicesResponse(_message.Message):
    __slots__ = ("org_id", "total_default_services", "created_count", "existing_count", "created_codes", "existing_codes")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    TOTAL_DEFAULT_SERVICES_FIELD_NUMBER: _ClassVar[int]
    CREATED_COUNT_FIELD_NUMBER: _ClassVar[int]
    EXISTING_COUNT_FIELD_NUMBER: _ClassVar[int]
    CREATED_CODES_FIELD_NUMBER: _ClassVar[int]
    EXISTING_CODES_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    total_default_services: int
    created_count: int
    existing_count: int
    created_codes: _containers.RepeatedScalarFieldContainer[str]
    existing_codes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, org_id: _Optional[str] = ..., total_default_services: _Optional[int] = ..., created_count: _Optional[int] = ..., existing_count: _Optional[int] = ..., created_codes: _Optional[_Iterable[str]] = ..., existing_codes: _Optional[_Iterable[str]] = ...) -> None: ...
