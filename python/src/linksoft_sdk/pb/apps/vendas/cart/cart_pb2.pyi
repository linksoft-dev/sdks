from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.apps.vendas.pedido import pedido_pb2 as _pedido_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ConvertToOrderRequest(_message.Message):
    __slots__ = ("cart_id",)
    CART_ID_FIELD_NUMBER: _ClassVar[int]
    cart_id: str
    def __init__(self, cart_id: _Optional[str] = ...) -> None: ...

class ConvertToOrderResponse(_message.Message):
    __slots__ = ("order", "message", "warning")
    ORDER_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    WARNING_FIELD_NUMBER: _ClassVar[int]
    order: _pedido_pb2.Pedido
    message: str
    warning: str
    def __init__(self, order: _Optional[_Union[_pedido_pb2.Pedido, _Mapping]] = ..., message: _Optional[str] = ..., warning: _Optional[str] = ...) -> None: ...
