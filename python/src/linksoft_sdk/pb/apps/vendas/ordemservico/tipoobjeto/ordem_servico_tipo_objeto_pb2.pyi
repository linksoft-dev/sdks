from google.api import annotations_pb2 as _annotations_pb2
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

class TipoObjeto(_message.Message):
    __slots__ = ("id", "nome", "fields")
    ID_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    nome: str
    fields: _metadata_pb2.BasicFields
    def __init__(self, id: _Optional[str] = ..., nome: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ...) -> None: ...

class CreateTipoObjetoRequest(_message.Message):
    __slots__ = ("tipoObjeto",)
    TIPOOBJETO_FIELD_NUMBER: _ClassVar[int]
    tipoObjeto: TipoObjeto
    def __init__(self, tipoObjeto: _Optional[_Union[TipoObjeto, _Mapping]] = ...) -> None: ...

class CreateTipoObjetoResponse(_message.Message):
    __slots__ = ("tipoObjeto",)
    TIPOOBJETO_FIELD_NUMBER: _ClassVar[int]
    tipoObjeto: TipoObjeto
    def __init__(self, tipoObjeto: _Optional[_Union[TipoObjeto, _Mapping]] = ...) -> None: ...

class UpdateTipoObjetoRequest(_message.Message):
    __slots__ = ("id", "tipoObjeto", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    TIPOOBJETO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    tipoObjeto: TipoObjeto
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., tipoObjeto: _Optional[_Union[TipoObjeto, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateTipoObjetoResponse(_message.Message):
    __slots__ = ("tipoObjeto",)
    TIPOOBJETO_FIELD_NUMBER: _ClassVar[int]
    tipoObjeto: TipoObjeto
    def __init__(self, tipoObjeto: _Optional[_Union[TipoObjeto, _Mapping]] = ...) -> None: ...

class DeleteTipoObjetoRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteTipoObjetoResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetTipoObjetoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetTipoObjetoResponse(_message.Message):
    __slots__ = ("tipoObjeto",)
    TIPOOBJETO_FIELD_NUMBER: _ClassVar[int]
    tipoObjeto: TipoObjeto
    def __init__(self, tipoObjeto: _Optional[_Union[TipoObjeto, _Mapping]] = ...) -> None: ...

class ListTipoObjetoRequest(_message.Message):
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

class ListTipoObjetoResponse(_message.Message):
    __slots__ = ("tipoObjetoList", "next_page_token")
    TIPOOBJETOLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    tipoObjetoList: _containers.RepeatedCompositeFieldContainer[TipoObjeto]
    next_page_token: str
    def __init__(self, tipoObjetoList: _Optional[_Iterable[_Union[TipoObjeto, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...
