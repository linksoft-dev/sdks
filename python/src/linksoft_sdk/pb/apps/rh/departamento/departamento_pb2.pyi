import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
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

class Departamento(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "nome", "descricao", "centro_custo_id", "centro_custo_nome", "responsavel_id", "responsavel_nome", "ativo")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    CENTRO_CUSTO_ID_FIELD_NUMBER: _ClassVar[int]
    CENTRO_CUSTO_NOME_FIELD_NUMBER: _ClassVar[int]
    RESPONSAVEL_ID_FIELD_NUMBER: _ClassVar[int]
    RESPONSAVEL_NOME_FIELD_NUMBER: _ClassVar[int]
    ATIVO_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    fields: _metadata_pb2.BasicFields
    nome: str
    descricao: str
    centro_custo_id: str
    centro_custo_nome: str
    responsavel_id: str
    responsavel_nome: str
    ativo: bool
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., nome: _Optional[str] = ..., descricao: _Optional[str] = ..., centro_custo_id: _Optional[str] = ..., centro_custo_nome: _Optional[str] = ..., responsavel_id: _Optional[str] = ..., responsavel_nome: _Optional[str] = ..., ativo: _Optional[bool] = ...) -> None: ...

class CreateDepartamentoRequest(_message.Message):
    __slots__ = ("departamento",)
    DEPARTAMENTO_FIELD_NUMBER: _ClassVar[int]
    departamento: Departamento
    def __init__(self, departamento: _Optional[_Union[Departamento, _Mapping]] = ...) -> None: ...

class CreateDepartamentoResponse(_message.Message):
    __slots__ = ("departamento",)
    DEPARTAMENTO_FIELD_NUMBER: _ClassVar[int]
    departamento: Departamento
    def __init__(self, departamento: _Optional[_Union[Departamento, _Mapping]] = ...) -> None: ...

class UpdateDepartamentoRequest(_message.Message):
    __slots__ = ("id", "departamento", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    DEPARTAMENTO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    departamento: Departamento
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., departamento: _Optional[_Union[Departamento, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateDepartamentoResponse(_message.Message):
    __slots__ = ("departamento",)
    DEPARTAMENTO_FIELD_NUMBER: _ClassVar[int]
    departamento: Departamento
    def __init__(self, departamento: _Optional[_Union[Departamento, _Mapping]] = ...) -> None: ...

class DeleteDepartamentoRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteDepartamentoResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetDepartamentoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetDepartamentoResponse(_message.Message):
    __slots__ = ("departamento",)
    DEPARTAMENTO_FIELD_NUMBER: _ClassVar[int]
    departamento: Departamento
    def __init__(self, departamento: _Optional[_Union[Departamento, _Mapping]] = ...) -> None: ...

class ListDepartamentoRequest(_message.Message):
    __slots__ = ("ids", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListDepartamentoResponse(_message.Message):
    __slots__ = ("departamento_list",)
    DEPARTAMENTO_LIST_FIELD_NUMBER: _ClassVar[int]
    departamento_list: _containers.RepeatedCompositeFieldContainer[Departamento]
    def __init__(self, departamento_list: _Optional[_Iterable[_Union[Departamento, _Mapping]]] = ...) -> None: ...
