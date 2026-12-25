import datetime

from google.api import annotations_pb2 as _annotations_pb2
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

class Sorteio(_message.Message):
    __slots__ = ("createdAt", "updatedAt", "userId", "userName", "id", "fields", "nome", "aCada", "cupomImpressao")
    CREATEDAT_FIELD_NUMBER: _ClassVar[int]
    UPDATEDAT_FIELD_NUMBER: _ClassVar[int]
    USERID_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    ACADA_FIELD_NUMBER: _ClassVar[int]
    CUPOMIMPRESSAO_FIELD_NUMBER: _ClassVar[int]
    createdAt: _timestamp_pb2.Timestamp
    updatedAt: _timestamp_pb2.Timestamp
    userId: str
    userName: str
    id: str
    fields: _metadata_pb2.BasicFields
    nome: str
    aCada: float
    cupomImpressao: str
    def __init__(self, createdAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updatedAt: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., userId: _Optional[str] = ..., userName: _Optional[str] = ..., id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., nome: _Optional[str] = ..., aCada: _Optional[float] = ..., cupomImpressao: _Optional[str] = ...) -> None: ...

class CreateSorteioRequest(_message.Message):
    __slots__ = ("sorteio",)
    SORTEIO_FIELD_NUMBER: _ClassVar[int]
    sorteio: Sorteio
    def __init__(self, sorteio: _Optional[_Union[Sorteio, _Mapping]] = ...) -> None: ...

class CreateSorteioResponse(_message.Message):
    __slots__ = ("sorteio",)
    SORTEIO_FIELD_NUMBER: _ClassVar[int]
    sorteio: Sorteio
    def __init__(self, sorteio: _Optional[_Union[Sorteio, _Mapping]] = ...) -> None: ...

class UpdateSorteioRequest(_message.Message):
    __slots__ = ("id", "sorteio", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    SORTEIO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    sorteio: Sorteio
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., sorteio: _Optional[_Union[Sorteio, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateSorteioResponse(_message.Message):
    __slots__ = ("sorteio",)
    SORTEIO_FIELD_NUMBER: _ClassVar[int]
    sorteio: Sorteio
    def __init__(self, sorteio: _Optional[_Union[Sorteio, _Mapping]] = ...) -> None: ...

class DeleteSorteioRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteSorteioResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetSorteioRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetSorteioResponse(_message.Message):
    __slots__ = ("sorteio",)
    SORTEIO_FIELD_NUMBER: _ClassVar[int]
    sorteio: Sorteio
    def __init__(self, sorteio: _Optional[_Union[Sorteio, _Mapping]] = ...) -> None: ...

class ListSorteioRequest(_message.Message):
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

class ListSorteioResponse(_message.Message):
    __slots__ = ("sorteioList", "next_page_token")
    SORTEIOLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    sorteioList: _containers.RepeatedCompositeFieldContainer[Sorteio]
    next_page_token: str
    def __init__(self, sorteioList: _Optional[_Iterable[_Union[Sorteio, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class ImprimirSorteioRequest(_message.Message):
    __slots__ = ("id", "cuponsIds")
    ID_FIELD_NUMBER: _ClassVar[int]
    CUPONSIDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    cuponsIds: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., cuponsIds: _Optional[_Iterable[str]] = ...) -> None: ...

class ImprimirSorteioResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _report_pb2.Response
    def __init__(self, response: _Optional[_Union[_report_pb2.Response, _Mapping]] = ...) -> None: ...
