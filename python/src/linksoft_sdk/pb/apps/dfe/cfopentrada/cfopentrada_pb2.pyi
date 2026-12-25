import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CfopEntrada(_message.Message):
    __slots__ = ("createdAt", "updatedAt", "userId", "userName", "id", "sufixo", "descricao", "sufixo_entrada", "sufixo_uso_consumo", "icms_cst", "icms_csosn", "padrao", "somente_leitura")
    CREATEDAT_FIELD_NUMBER: _ClassVar[int]
    UPDATEDAT_FIELD_NUMBER: _ClassVar[int]
    USERID_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    SUFIXO_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    SUFIXO_ENTRADA_FIELD_NUMBER: _ClassVar[int]
    SUFIXO_USO_CONSUMO_FIELD_NUMBER: _ClassVar[int]
    ICMS_CST_FIELD_NUMBER: _ClassVar[int]
    ICMS_CSOSN_FIELD_NUMBER: _ClassVar[int]
    PADRAO_FIELD_NUMBER: _ClassVar[int]
    SOMENTE_LEITURA_FIELD_NUMBER: _ClassVar[int]
    createdAt: _timestamp_pb2.Timestamp
    updatedAt: _timestamp_pb2.Timestamp
    userId: str
    userName: str
    id: str
    sufixo: str
    descricao: str
    sufixo_entrada: str
    sufixo_uso_consumo: str
    icms_cst: str
    icms_csosn: str
    padrao: bool
    somente_leitura: bool
    def __init__(self, createdAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updatedAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., userId: _Optional[str] = ..., userName: _Optional[str] = ..., id: _Optional[str] = ..., sufixo: _Optional[str] = ..., descricao: _Optional[str] = ..., sufixo_entrada: _Optional[str] = ..., sufixo_uso_consumo: _Optional[str] = ..., icms_cst: _Optional[str] = ..., icms_csosn: _Optional[str] = ..., padrao: _Optional[bool] = ..., somente_leitura: _Optional[bool] = ...) -> None: ...

class CreateCfopEntradaRequest(_message.Message):
    __slots__ = ("cfopEntrada",)
    CFOPENTRADA_FIELD_NUMBER: _ClassVar[int]
    cfopEntrada: CfopEntrada
    def __init__(self, cfopEntrada: _Optional[_Union[CfopEntrada, _Mapping]] = ...) -> None: ...

class CreateCfopEntradaResponse(_message.Message):
    __slots__ = ("cfopEntrada",)
    CFOPENTRADA_FIELD_NUMBER: _ClassVar[int]
    cfopEntrada: CfopEntrada
    def __init__(self, cfopEntrada: _Optional[_Union[CfopEntrada, _Mapping]] = ...) -> None: ...

class UpdateCfopEntradaRequest(_message.Message):
    __slots__ = ("id", "cfopEntrada", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    CFOPENTRADA_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    cfopEntrada: CfopEntrada
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., cfopEntrada: _Optional[_Union[CfopEntrada, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateCfopEntradaResponse(_message.Message):
    __slots__ = ("cfopEntrada",)
    CFOPENTRADA_FIELD_NUMBER: _ClassVar[int]
    cfopEntrada: CfopEntrada
    def __init__(self, cfopEntrada: _Optional[_Union[CfopEntrada, _Mapping]] = ...) -> None: ...

class DeleteCfopEntradaRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteCfopEntradaResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetCfopEntradaRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetCfopEntradaResponse(_message.Message):
    __slots__ = ("cfopEntrada",)
    CFOPENTRADA_FIELD_NUMBER: _ClassVar[int]
    cfopEntrada: CfopEntrada
    def __init__(self, cfopEntrada: _Optional[_Union[CfopEntrada, _Mapping]] = ...) -> None: ...

class ListCfopEntradaRequest(_message.Message):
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

class ListCfopEntradaResponse(_message.Message):
    __slots__ = ("cfopEntradaList", "next_page_token")
    CFOPENTRADALIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    cfopEntradaList: _containers.RepeatedCompositeFieldContainer[CfopEntrada]
    next_page_token: str
    def __init__(self, cfopEntradaList: _Optional[_Iterable[_Union[CfopEntrada, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...
