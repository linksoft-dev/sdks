import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class TipoEscala(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIPO_ESCALA_UNSPECIFIED: _ClassVar[TipoEscala]
    TIPO_ESCALA_SEMANAL: _ClassVar[TipoEscala]
    TIPO_ESCALA_REVEZAMENTO: _ClassVar[TipoEscala]
TIPO_ESCALA_UNSPECIFIED: TipoEscala
TIPO_ESCALA_SEMANAL: TipoEscala
TIPO_ESCALA_REVEZAMENTO: TipoEscala

class Escala(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "nome", "tipo", "dias", "dias_trabalho", "dias_folga", "tolerancia_minutos", "carga_semanal_minutos", "descricao", "ativo")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    DIAS_FIELD_NUMBER: _ClassVar[int]
    DIAS_TRABALHO_FIELD_NUMBER: _ClassVar[int]
    DIAS_FOLGA_FIELD_NUMBER: _ClassVar[int]
    TOLERANCIA_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    CARGA_SEMANAL_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    ATIVO_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    fields: _metadata_pb2.BasicFields
    nome: str
    tipo: TipoEscala
    dias: _containers.RepeatedCompositeFieldContainer[EscalaDia]
    dias_trabalho: int
    dias_folga: int
    tolerancia_minutos: int
    carga_semanal_minutos: int
    descricao: str
    ativo: bool
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., nome: _Optional[str] = ..., tipo: _Optional[_Union[TipoEscala, str]] = ..., dias: _Optional[_Iterable[_Union[EscalaDia, _Mapping]]] = ..., dias_trabalho: _Optional[int] = ..., dias_folga: _Optional[int] = ..., tolerancia_minutos: _Optional[int] = ..., carga_semanal_minutos: _Optional[int] = ..., descricao: _Optional[str] = ..., ativo: _Optional[bool] = ...) -> None: ...

class EscalaDia(_message.Message):
    __slots__ = ("dia_semana", "entrada", "saida_intervalo", "retorno_intervalo", "saida", "minutos")
    DIA_SEMANA_FIELD_NUMBER: _ClassVar[int]
    ENTRADA_FIELD_NUMBER: _ClassVar[int]
    SAIDA_INTERVALO_FIELD_NUMBER: _ClassVar[int]
    RETORNO_INTERVALO_FIELD_NUMBER: _ClassVar[int]
    SAIDA_FIELD_NUMBER: _ClassVar[int]
    MINUTOS_FIELD_NUMBER: _ClassVar[int]
    dia_semana: int
    entrada: str
    saida_intervalo: str
    retorno_intervalo: str
    saida: str
    minutos: int
    def __init__(self, dia_semana: _Optional[int] = ..., entrada: _Optional[str] = ..., saida_intervalo: _Optional[str] = ..., retorno_intervalo: _Optional[str] = ..., saida: _Optional[str] = ..., minutos: _Optional[int] = ...) -> None: ...

class CreateEscalaRequest(_message.Message):
    __slots__ = ("escala",)
    ESCALA_FIELD_NUMBER: _ClassVar[int]
    escala: Escala
    def __init__(self, escala: _Optional[_Union[Escala, _Mapping]] = ...) -> None: ...

class CreateEscalaResponse(_message.Message):
    __slots__ = ("escala",)
    ESCALA_FIELD_NUMBER: _ClassVar[int]
    escala: Escala
    def __init__(self, escala: _Optional[_Union[Escala, _Mapping]] = ...) -> None: ...

class UpdateEscalaRequest(_message.Message):
    __slots__ = ("id", "escala", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    ESCALA_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    escala: Escala
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., escala: _Optional[_Union[Escala, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateEscalaResponse(_message.Message):
    __slots__ = ("escala",)
    ESCALA_FIELD_NUMBER: _ClassVar[int]
    escala: Escala
    def __init__(self, escala: _Optional[_Union[Escala, _Mapping]] = ...) -> None: ...

class DeleteEscalaRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteEscalaResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetEscalaRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetEscalaResponse(_message.Message):
    __slots__ = ("escala",)
    ESCALA_FIELD_NUMBER: _ClassVar[int]
    escala: Escala
    def __init__(self, escala: _Optional[_Union[Escala, _Mapping]] = ...) -> None: ...

class ListEscalaRequest(_message.Message):
    __slots__ = ("ids", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListEscalaResponse(_message.Message):
    __slots__ = ("escala_list",)
    ESCALA_LIST_FIELD_NUMBER: _ClassVar[int]
    escala_list: _containers.RepeatedCompositeFieldContainer[Escala]
    def __init__(self, escala_list: _Optional[_Iterable[_Union[Escala, _Mapping]]] = ...) -> None: ...
