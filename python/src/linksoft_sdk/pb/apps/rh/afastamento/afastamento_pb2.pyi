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
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class TipoAfastamento(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIPO_AFASTAMENTO_UNSPECIFIED: _ClassVar[TipoAfastamento]
    TIPO_AFASTAMENTO_ATESTADO_MEDICO: _ClassVar[TipoAfastamento]
    TIPO_AFASTAMENTO_COMPARECIMENTO: _ClassVar[TipoAfastamento]
    TIPO_AFASTAMENTO_LICENCA_MATERNIDADE: _ClassVar[TipoAfastamento]
    TIPO_AFASTAMENTO_LICENCA_PATERNIDADE: _ClassVar[TipoAfastamento]
    TIPO_AFASTAMENTO_ACIDENTE_TRABALHO: _ClassVar[TipoAfastamento]
    TIPO_AFASTAMENTO_AUXILIO_DOENCA: _ClassVar[TipoAfastamento]
    TIPO_AFASTAMENTO_FALTA_JUSTIFICADA: _ClassVar[TipoAfastamento]
    TIPO_AFASTAMENTO_LICENCA_NAO_REMUNERADA: _ClassVar[TipoAfastamento]
    TIPO_AFASTAMENTO_SUSPENSAO: _ClassVar[TipoAfastamento]
    TIPO_AFASTAMENTO_OUTRO: _ClassVar[TipoAfastamento]
TIPO_AFASTAMENTO_UNSPECIFIED: TipoAfastamento
TIPO_AFASTAMENTO_ATESTADO_MEDICO: TipoAfastamento
TIPO_AFASTAMENTO_COMPARECIMENTO: TipoAfastamento
TIPO_AFASTAMENTO_LICENCA_MATERNIDADE: TipoAfastamento
TIPO_AFASTAMENTO_LICENCA_PATERNIDADE: TipoAfastamento
TIPO_AFASTAMENTO_ACIDENTE_TRABALHO: TipoAfastamento
TIPO_AFASTAMENTO_AUXILIO_DOENCA: TipoAfastamento
TIPO_AFASTAMENTO_FALTA_JUSTIFICADA: TipoAfastamento
TIPO_AFASTAMENTO_LICENCA_NAO_REMUNERADA: TipoAfastamento
TIPO_AFASTAMENTO_SUSPENSAO: TipoAfastamento
TIPO_AFASTAMENTO_OUTRO: TipoAfastamento

class Afastamento(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "colaborador_id", "colaborador_nome", "tipo", "inicio", "fim", "dias", "hora_inicio", "hora_fim", "remunerado", "cid", "profissional", "registro_profissional", "obs", "situacao", "origem", "inicio_dia", "fim_dia", "resposta", "respondido_por", "respondido_em")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_NOME_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    INICIO_FIELD_NUMBER: _ClassVar[int]
    FIM_FIELD_NUMBER: _ClassVar[int]
    DIAS_FIELD_NUMBER: _ClassVar[int]
    HORA_INICIO_FIELD_NUMBER: _ClassVar[int]
    HORA_FIM_FIELD_NUMBER: _ClassVar[int]
    REMUNERADO_FIELD_NUMBER: _ClassVar[int]
    CID_FIELD_NUMBER: _ClassVar[int]
    PROFISSIONAL_FIELD_NUMBER: _ClassVar[int]
    REGISTRO_PROFISSIONAL_FIELD_NUMBER: _ClassVar[int]
    OBS_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_FIELD_NUMBER: _ClassVar[int]
    INICIO_DIA_FIELD_NUMBER: _ClassVar[int]
    FIM_DIA_FIELD_NUMBER: _ClassVar[int]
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
    tipo: TipoAfastamento
    inicio: _timestamp_pb2.Timestamp
    fim: _timestamp_pb2.Timestamp
    dias: int
    hora_inicio: str
    hora_fim: str
    remunerado: bool
    cid: str
    profissional: str
    registro_profissional: str
    obs: str
    situacao: _comum_pb2.SituacaoSolicitacao
    origem: _comum_pb2.OrigemSolicitacao
    inicio_dia: str
    fim_dia: str
    resposta: str
    respondido_por: str
    respondido_em: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., colaborador_id: _Optional[str] = ..., colaborador_nome: _Optional[str] = ..., tipo: _Optional[_Union[TipoAfastamento, str]] = ..., inicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., fim: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., dias: _Optional[int] = ..., hora_inicio: _Optional[str] = ..., hora_fim: _Optional[str] = ..., remunerado: _Optional[bool] = ..., cid: _Optional[str] = ..., profissional: _Optional[str] = ..., registro_profissional: _Optional[str] = ..., obs: _Optional[str] = ..., situacao: _Optional[_Union[_comum_pb2.SituacaoSolicitacao, str]] = ..., origem: _Optional[_Union[_comum_pb2.OrigemSolicitacao, str]] = ..., inicio_dia: _Optional[str] = ..., fim_dia: _Optional[str] = ..., resposta: _Optional[str] = ..., respondido_por: _Optional[str] = ..., respondido_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CreateAfastamentoRequest(_message.Message):
    __slots__ = ("afastamento",)
    AFASTAMENTO_FIELD_NUMBER: _ClassVar[int]
    afastamento: Afastamento
    def __init__(self, afastamento: _Optional[_Union[Afastamento, _Mapping]] = ...) -> None: ...

class CreateAfastamentoResponse(_message.Message):
    __slots__ = ("afastamento",)
    AFASTAMENTO_FIELD_NUMBER: _ClassVar[int]
    afastamento: Afastamento
    def __init__(self, afastamento: _Optional[_Union[Afastamento, _Mapping]] = ...) -> None: ...

class UpdateAfastamentoRequest(_message.Message):
    __slots__ = ("id", "afastamento", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    AFASTAMENTO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    afastamento: Afastamento
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., afastamento: _Optional[_Union[Afastamento, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateAfastamentoResponse(_message.Message):
    __slots__ = ("afastamento",)
    AFASTAMENTO_FIELD_NUMBER: _ClassVar[int]
    afastamento: Afastamento
    def __init__(self, afastamento: _Optional[_Union[Afastamento, _Mapping]] = ...) -> None: ...

class DeleteAfastamentoRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteAfastamentoResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetAfastamentoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetAfastamentoResponse(_message.Message):
    __slots__ = ("afastamento",)
    AFASTAMENTO_FIELD_NUMBER: _ClassVar[int]
    afastamento: Afastamento
    def __init__(self, afastamento: _Optional[_Union[Afastamento, _Mapping]] = ...) -> None: ...

class ListAfastamentoRequest(_message.Message):
    __slots__ = ("ids", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListAfastamentoResponse(_message.Message):
    __slots__ = ("afastamento_list",)
    AFASTAMENTO_LIST_FIELD_NUMBER: _ClassVar[int]
    afastamento_list: _containers.RepeatedCompositeFieldContainer[Afastamento]
    def __init__(self, afastamento_list: _Optional[_Iterable[_Union[Afastamento, _Mapping]]] = ...) -> None: ...

class AprovarAfastamentoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class AprovarAfastamentoResponse(_message.Message):
    __slots__ = ("afastamento",)
    AFASTAMENTO_FIELD_NUMBER: _ClassVar[int]
    afastamento: Afastamento
    def __init__(self, afastamento: _Optional[_Union[Afastamento, _Mapping]] = ...) -> None: ...

class RecusarAfastamentoRequest(_message.Message):
    __slots__ = ("id", "motivo")
    ID_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    id: str
    motivo: str
    def __init__(self, id: _Optional[str] = ..., motivo: _Optional[str] = ...) -> None: ...

class RecusarAfastamentoResponse(_message.Message):
    __slots__ = ("afastamento",)
    AFASTAMENTO_FIELD_NUMBER: _ClassVar[int]
    afastamento: Afastamento
    def __init__(self, afastamento: _Optional[_Union[Afastamento, _Mapping]] = ...) -> None: ...
