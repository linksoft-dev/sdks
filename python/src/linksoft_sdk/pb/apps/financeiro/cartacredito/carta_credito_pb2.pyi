import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.apps.report import report_pb2 as _report_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CartaCredito(_message.Message):
    __slots__ = ("createdAt", "updatedAt", "userId", "userName", "id", "numero", "pessoa", "valor", "valorUtilizado", "valorDisponivel", "vencimento", "obs", "devolucaoId", "historico", "codigo")
    CREATEDAT_FIELD_NUMBER: _ClassVar[int]
    UPDATEDAT_FIELD_NUMBER: _ClassVar[int]
    USERID_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    PESSOA_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    VALORUTILIZADO_FIELD_NUMBER: _ClassVar[int]
    VALORDISPONIVEL_FIELD_NUMBER: _ClassVar[int]
    VENCIMENTO_FIELD_NUMBER: _ClassVar[int]
    OBS_FIELD_NUMBER: _ClassVar[int]
    DEVOLUCAOID_FIELD_NUMBER: _ClassVar[int]
    HISTORICO_FIELD_NUMBER: _ClassVar[int]
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    createdAt: _timestamp_pb2.Timestamp
    updatedAt: _timestamp_pb2.Timestamp
    userId: str
    userName: str
    id: str
    numero: int
    pessoa: Pessoa
    valor: float
    valorUtilizado: float
    valorDisponivel: float
    vencimento: _timestamp_pb2.Timestamp
    obs: str
    devolucaoId: str
    historico: _containers.RepeatedCompositeFieldContainer[Historico]
    codigo: str
    def __init__(self, createdAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updatedAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., userId: _Optional[str] = ..., userName: _Optional[str] = ..., id: _Optional[str] = ..., numero: _Optional[int] = ..., pessoa: _Optional[_Union[Pessoa, _Mapping]] = ..., valor: _Optional[float] = ..., valorUtilizado: _Optional[float] = ..., valorDisponivel: _Optional[float] = ..., vencimento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., obs: _Optional[str] = ..., devolucaoId: _Optional[str] = ..., historico: _Optional[_Iterable[_Union[Historico, _Mapping]]] = ..., codigo: _Optional[str] = ...) -> None: ...

class Historico(_message.Message):
    __slots__ = ("createdAt", "usuario", "valorUtilizado", "saldoRestante", "id")
    CREATEDAT_FIELD_NUMBER: _ClassVar[int]
    USUARIO_FIELD_NUMBER: _ClassVar[int]
    VALORUTILIZADO_FIELD_NUMBER: _ClassVar[int]
    SALDORESTANTE_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    createdAt: _timestamp_pb2.Timestamp
    usuario: str
    valorUtilizado: float
    saldoRestante: float
    id: str
    def __init__(self, createdAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., usuario: _Optional[str] = ..., valorUtilizado: _Optional[float] = ..., saldoRestante: _Optional[float] = ..., id: _Optional[str] = ...) -> None: ...

class Pessoa(_message.Message):
    __slots__ = ("id", "nome", "cpfCnpj")
    ID_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    CPFCNPJ_FIELD_NUMBER: _ClassVar[int]
    id: str
    nome: str
    cpfCnpj: str
    def __init__(self, id: _Optional[str] = ..., nome: _Optional[str] = ..., cpfCnpj: _Optional[str] = ...) -> None: ...

class CreateCartaCreditoRequest(_message.Message):
    __slots__ = ("cartaCredito",)
    CARTACREDITO_FIELD_NUMBER: _ClassVar[int]
    cartaCredito: CartaCredito
    def __init__(self, cartaCredito: _Optional[_Union[CartaCredito, _Mapping]] = ...) -> None: ...

class CreateCartaCreditoResponse(_message.Message):
    __slots__ = ("cartaCredito",)
    CARTACREDITO_FIELD_NUMBER: _ClassVar[int]
    cartaCredito: CartaCredito
    def __init__(self, cartaCredito: _Optional[_Union[CartaCredito, _Mapping]] = ...) -> None: ...

class UpdateCartaCreditoRequest(_message.Message):
    __slots__ = ("id", "cartaCredito", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    CARTACREDITO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    cartaCredito: CartaCredito
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., cartaCredito: _Optional[_Union[CartaCredito, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateCartaCreditoResponse(_message.Message):
    __slots__ = ("cartaCredito",)
    CARTACREDITO_FIELD_NUMBER: _ClassVar[int]
    cartaCredito: CartaCredito
    def __init__(self, cartaCredito: _Optional[_Union[CartaCredito, _Mapping]] = ...) -> None: ...

class DeleteCartaCreditoRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteCartaCreditoResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetCartaCreditoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetCartaCreditoResponse(_message.Message):
    __slots__ = ("cartaCredito",)
    CARTACREDITO_FIELD_NUMBER: _ClassVar[int]
    cartaCredito: CartaCredito
    def __init__(self, cartaCredito: _Optional[_Union[CartaCredito, _Mapping]] = ...) -> None: ...

class ListCartaCreditoRequest(_message.Message):
    __slots__ = ("ids", "page_size", "page_token", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    page_size: int
    page_token: str
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListCartaCreditoResponse(_message.Message):
    __slots__ = ("cartaCreditoList", "next_page_token")
    CARTACREDITOLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    cartaCreditoList: _containers.RepeatedCompositeFieldContainer[CartaCredito]
    next_page_token: str
    def __init__(self, cartaCreditoList: _Optional[_Iterable[_Union[CartaCredito, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class PrintCartaCreditoRequest(_message.Message):
    __slots__ = ("ids",)
    IDS_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, ids: _Optional[_Iterable[str]] = ...) -> None: ...

class PrintCartaCreditoResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _report_pb2.Response
    def __init__(self, response: _Optional[_Union[_report_pb2.Response, _Mapping]] = ...) -> None: ...

class RegistraUtilizacaoRequest(_message.Message):
    __slots__ = ("id", "numero", "valor", "codigo")
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    id: str
    numero: int
    valor: float
    codigo: str
    def __init__(self, id: _Optional[str] = ..., numero: _Optional[int] = ..., valor: _Optional[float] = ..., codigo: _Optional[str] = ...) -> None: ...

class RegistraUtilizacaoResponse(_message.Message):
    __slots__ = ("cartaCredito",)
    CARTACREDITO_FIELD_NUMBER: _ClassVar[int]
    cartaCredito: CartaCredito
    def __init__(self, cartaCredito: _Optional[_Union[CartaCredito, _Mapping]] = ...) -> None: ...
