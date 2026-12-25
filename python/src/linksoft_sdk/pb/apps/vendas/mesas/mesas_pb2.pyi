from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.apps.vendas.pedido import pedido_pb2 as _pedido_pb2
from linksoft_sdk.pb.apps.vendas.pedido import pedido_mesa_pb2 as _pedido_mesa_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GetStatusRequest(_message.Message):
    __slots__ = ("sector", "status")
    SECTOR_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    sector: str
    status: _pedido_mesa_pb2.ConsumptionStatus
    def __init__(self, sector: _Optional[str] = ..., status: _Optional[_Union[_pedido_mesa_pb2.ConsumptionStatus, str]] = ...) -> None: ...

class GetStatusResponse(_message.Message):
    __slots__ = ("orders", "total_free", "total_occupied", "total_reserved", "total_closing", "total_blocked")
    ORDERS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FREE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_OCCUPIED_FIELD_NUMBER: _ClassVar[int]
    TOTAL_RESERVED_FIELD_NUMBER: _ClassVar[int]
    TOTAL_CLOSING_FIELD_NUMBER: _ClassVar[int]
    TOTAL_BLOCKED_FIELD_NUMBER: _ClassVar[int]
    orders: _containers.RepeatedCompositeFieldContainer[_pedido_pb2.Pedido]
    total_free: int
    total_occupied: int
    total_reserved: int
    total_closing: int
    total_blocked: int
    def __init__(self, orders: _Optional[_Iterable[_Union[_pedido_pb2.Pedido, _Mapping]]] = ..., total_free: _Optional[int] = ..., total_occupied: _Optional[int] = ..., total_reserved: _Optional[int] = ..., total_closing: _Optional[int] = ..., total_blocked: _Optional[int] = ...) -> None: ...

class GetByNumberRequest(_message.Message):
    __slots__ = ("number", "sector")
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    SECTOR_FIELD_NUMBER: _ClassVar[int]
    number: int
    sector: str
    def __init__(self, number: _Optional[int] = ..., sector: _Optional[str] = ...) -> None: ...

class GetByNumberResponse(_message.Message):
    __slots__ = ("order", "has_open_order")
    ORDER_FIELD_NUMBER: _ClassVar[int]
    HAS_OPEN_ORDER_FIELD_NUMBER: _ClassVar[int]
    order: _pedido_pb2.Pedido
    has_open_order: bool
    def __init__(self, order: _Optional[_Union[_pedido_pb2.Pedido, _Mapping]] = ..., has_open_order: _Optional[bool] = ...) -> None: ...

class GetByNfcUidRequest(_message.Message):
    __slots__ = ("nfc_uid",)
    NFC_UID_FIELD_NUMBER: _ClassVar[int]
    nfc_uid: str
    def __init__(self, nfc_uid: _Optional[str] = ...) -> None: ...

class GetByNfcUidResponse(_message.Message):
    __slots__ = ("order", "has_open_order")
    ORDER_FIELD_NUMBER: _ClassVar[int]
    HAS_OPEN_ORDER_FIELD_NUMBER: _ClassVar[int]
    order: _pedido_pb2.Pedido
    has_open_order: bool
    def __init__(self, order: _Optional[_Union[_pedido_pb2.Pedido, _Mapping]] = ..., has_open_order: _Optional[bool] = ...) -> None: ...

class TransferRequest(_message.Message):
    __slots__ = ("order_id", "from_number", "from_sector", "to_number", "to_sector", "reason")
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    FROM_NUMBER_FIELD_NUMBER: _ClassVar[int]
    FROM_SECTOR_FIELD_NUMBER: _ClassVar[int]
    TO_NUMBER_FIELD_NUMBER: _ClassVar[int]
    TO_SECTOR_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    order_id: str
    from_number: int
    from_sector: str
    to_number: int
    to_sector: str
    reason: str
    def __init__(self, order_id: _Optional[str] = ..., from_number: _Optional[int] = ..., from_sector: _Optional[str] = ..., to_number: _Optional[int] = ..., to_sector: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class TransferResponse(_message.Message):
    __slots__ = ("success", "message", "order")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    success: bool
    message: str
    order: _pedido_pb2.Pedido
    def __init__(self, success: _Optional[bool] = ..., message: _Optional[str] = ..., order: _Optional[_Union[_pedido_pb2.Pedido, _Mapping]] = ...) -> None: ...

class ReleaseRequest(_message.Message):
    __slots__ = ("order_id",)
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    order_id: str
    def __init__(self, order_id: _Optional[str] = ...) -> None: ...

class ReleaseResponse(_message.Message):
    __slots__ = ("success", "message")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    success: bool
    message: str
    def __init__(self, success: _Optional[bool] = ..., message: _Optional[str] = ...) -> None: ...

class ReassignRequest(_message.Message):
    __slots__ = ("order_id",)
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    order_id: str
    def __init__(self, order_id: _Optional[str] = ...) -> None: ...

class ReassignResponse(_message.Message):
    __slots__ = ("success", "message", "order")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    success: bool
    message: str
    order: _pedido_pb2.Pedido
    def __init__(self, success: _Optional[bool] = ..., message: _Optional[str] = ..., order: _Optional[_Union[_pedido_pb2.Pedido, _Mapping]] = ...) -> None: ...
