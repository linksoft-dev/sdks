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

class Impressora(_message.Message):
    __slots__ = ("id", "nome", "tipoConexao", "host", "porta", "modelo", "ativo", "grupo", "setorId", "setorNome", "fields")
    ID_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    TIPOCONEXAO_FIELD_NUMBER: _ClassVar[int]
    HOST_FIELD_NUMBER: _ClassVar[int]
    PORTA_FIELD_NUMBER: _ClassVar[int]
    MODELO_FIELD_NUMBER: _ClassVar[int]
    ATIVO_FIELD_NUMBER: _ClassVar[int]
    GRUPO_FIELD_NUMBER: _ClassVar[int]
    SETORID_FIELD_NUMBER: _ClassVar[int]
    SETORNOME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    nome: str
    tipoConexao: str
    host: str
    porta: int
    modelo: int
    ativo: bool
    grupo: str
    setorId: str
    setorNome: str
    fields: _metadata_pb2.BasicFields
    def __init__(self, id: _Optional[str] = ..., nome: _Optional[str] = ..., tipoConexao: _Optional[str] = ..., host: _Optional[str] = ..., porta: _Optional[int] = ..., modelo: _Optional[int] = ..., ativo: _Optional[bool] = ..., grupo: _Optional[str] = ..., setorId: _Optional[str] = ..., setorNome: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ...) -> None: ...

class CreateImpressoraRequest(_message.Message):
    __slots__ = ("impressora",)
    IMPRESSORA_FIELD_NUMBER: _ClassVar[int]
    impressora: Impressora
    def __init__(self, impressora: _Optional[_Union[Impressora, _Mapping]] = ...) -> None: ...

class CreateImpressoraResponse(_message.Message):
    __slots__ = ("impressora",)
    IMPRESSORA_FIELD_NUMBER: _ClassVar[int]
    impressora: Impressora
    def __init__(self, impressora: _Optional[_Union[Impressora, _Mapping]] = ...) -> None: ...

class UpdateImpressoraRequest(_message.Message):
    __slots__ = ("id", "impressora", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    IMPRESSORA_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    impressora: Impressora
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., impressora: _Optional[_Union[Impressora, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateImpressoraResponse(_message.Message):
    __slots__ = ("impressora",)
    IMPRESSORA_FIELD_NUMBER: _ClassVar[int]
    impressora: Impressora
    def __init__(self, impressora: _Optional[_Union[Impressora, _Mapping]] = ...) -> None: ...

class DeleteImpressoraRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteImpressoraResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetImpressoraRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetImpressoraResponse(_message.Message):
    __slots__ = ("impressora",)
    IMPRESSORA_FIELD_NUMBER: _ClassVar[int]
    impressora: Impressora
    def __init__(self, impressora: _Optional[_Union[Impressora, _Mapping]] = ...) -> None: ...

class ListImpressoraRequest(_message.Message):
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

class ListImpressoraResponse(_message.Message):
    __slots__ = ("impressoraList", "next_page_token")
    IMPRESSORALIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    impressoraList: _containers.RepeatedCompositeFieldContainer[Impressora]
    next_page_token: str
    def __init__(self, impressoraList: _Optional[_Iterable[_Union[Impressora, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...
