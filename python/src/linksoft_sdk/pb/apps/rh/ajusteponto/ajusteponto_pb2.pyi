import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from linksoft_sdk.pb.apps.rh.comum import comum_pb2 as _comum_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AjustePonto(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "colaborador_id", "colaborador_nome", "dia", "horarios", "motivo", "situacao", "origem", "horarios_anteriores", "resposta", "respondido_por", "respondido_em")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_NOME_FIELD_NUMBER: _ClassVar[int]
    DIA_FIELD_NUMBER: _ClassVar[int]
    HORARIOS_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_FIELD_NUMBER: _ClassVar[int]
    HORARIOS_ANTERIORES_FIELD_NUMBER: _ClassVar[int]
    RESPOSTA_FIELD_NUMBER: _ClassVar[int]
    RESPONDIDO_POR_FIELD_NUMBER: _ClassVar[int]
    RESPONDIDO_EM_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    fields: _metadata_pb2.BasicFields
    colaborador_id: str
    colaborador_nome: str
    dia: str
    horarios: _containers.RepeatedScalarFieldContainer[str]
    motivo: str
    situacao: _comum_pb2.SituacaoSolicitacao
    origem: _comum_pb2.OrigemSolicitacao
    horarios_anteriores: _containers.RepeatedScalarFieldContainer[str]
    resposta: str
    respondido_por: str
    respondido_em: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., colaborador_id: _Optional[str] = ..., colaborador_nome: _Optional[str] = ..., dia: _Optional[str] = ..., horarios: _Optional[_Iterable[str]] = ..., motivo: _Optional[str] = ..., situacao: _Optional[_Union[_comum_pb2.SituacaoSolicitacao, str]] = ..., origem: _Optional[_Union[_comum_pb2.OrigemSolicitacao, str]] = ..., horarios_anteriores: _Optional[_Iterable[str]] = ..., resposta: _Optional[str] = ..., respondido_por: _Optional[str] = ..., respondido_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CreateAjustePontoRequest(_message.Message):
    __slots__ = ("ajuste_ponto",)
    AJUSTE_PONTO_FIELD_NUMBER: _ClassVar[int]
    ajuste_ponto: AjustePonto
    def __init__(self, ajuste_ponto: _Optional[_Union[AjustePonto, _Mapping]] = ...) -> None: ...

class CreateAjustePontoResponse(_message.Message):
    __slots__ = ("ajuste_ponto",)
    AJUSTE_PONTO_FIELD_NUMBER: _ClassVar[int]
    ajuste_ponto: AjustePonto
    def __init__(self, ajuste_ponto: _Optional[_Union[AjustePonto, _Mapping]] = ...) -> None: ...

class UpdateAjustePontoRequest(_message.Message):
    __slots__ = ("id", "ajuste_ponto", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    AJUSTE_PONTO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    ajuste_ponto: AjustePonto
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., ajuste_ponto: _Optional[_Union[AjustePonto, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateAjustePontoResponse(_message.Message):
    __slots__ = ("ajuste_ponto",)
    AJUSTE_PONTO_FIELD_NUMBER: _ClassVar[int]
    ajuste_ponto: AjustePonto
    def __init__(self, ajuste_ponto: _Optional[_Union[AjustePonto, _Mapping]] = ...) -> None: ...

class DeleteAjustePontoRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteAjustePontoResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetAjustePontoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetAjustePontoResponse(_message.Message):
    __slots__ = ("ajuste_ponto",)
    AJUSTE_PONTO_FIELD_NUMBER: _ClassVar[int]
    ajuste_ponto: AjustePonto
    def __init__(self, ajuste_ponto: _Optional[_Union[AjustePonto, _Mapping]] = ...) -> None: ...

class ListAjustePontoRequest(_message.Message):
    __slots__ = ("ids", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListAjustePontoResponse(_message.Message):
    __slots__ = ("ajuste_ponto_list",)
    AJUSTE_PONTO_LIST_FIELD_NUMBER: _ClassVar[int]
    ajuste_ponto_list: _containers.RepeatedCompositeFieldContainer[AjustePonto]
    def __init__(self, ajuste_ponto_list: _Optional[_Iterable[_Union[AjustePonto, _Mapping]]] = ...) -> None: ...

class AprovarAjustePontoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class AprovarAjustePontoResponse(_message.Message):
    __slots__ = ("ajuste_ponto",)
    AJUSTE_PONTO_FIELD_NUMBER: _ClassVar[int]
    ajuste_ponto: AjustePonto
    def __init__(self, ajuste_ponto: _Optional[_Union[AjustePonto, _Mapping]] = ...) -> None: ...

class RecusarAjustePontoRequest(_message.Message):
    __slots__ = ("id", "motivo")
    ID_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    id: str
    motivo: str
    def __init__(self, id: _Optional[str] = ..., motivo: _Optional[str] = ...) -> None: ...

class RecusarAjustePontoResponse(_message.Message):
    __slots__ = ("ajuste_ponto",)
    AJUSTE_PONTO_FIELD_NUMBER: _ClassVar[int]
    ajuste_ponto: AjustePonto
    def __init__(self, ajuste_ponto: _Optional[_Union[AjustePonto, _Mapping]] = ...) -> None: ...
