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

class SituacaoPeriodo(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_PERIODO_UNSPECIFIED: _ClassVar[SituacaoPeriodo]
    SITUACAO_PERIODO_EM_AQUISICAO: _ClassVar[SituacaoPeriodo]
    SITUACAO_PERIODO_DISPONIVEL: _ClassVar[SituacaoPeriodo]
    SITUACAO_PERIODO_VENCIDO: _ClassVar[SituacaoPeriodo]
    SITUACAO_PERIODO_QUITADO: _ClassVar[SituacaoPeriodo]
SITUACAO_PERIODO_UNSPECIFIED: SituacaoPeriodo
SITUACAO_PERIODO_EM_AQUISICAO: SituacaoPeriodo
SITUACAO_PERIODO_DISPONIVEL: SituacaoPeriodo
SITUACAO_PERIODO_VENCIDO: SituacaoPeriodo
SITUACAO_PERIODO_QUITADO: SituacaoPeriodo

class Ferias(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "colaborador_id", "colaborador_nome", "aquisitivo_inicio", "aquisitivo_fim", "inicio", "fim", "dias", "dias_abono", "situacao", "origem", "valor_ferias", "valor_terco", "valor_abono", "obs", "inicio_dia", "fim_dia", "resposta", "respondido_por", "respondido_em")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_NOME_FIELD_NUMBER: _ClassVar[int]
    AQUISITIVO_INICIO_FIELD_NUMBER: _ClassVar[int]
    AQUISITIVO_FIM_FIELD_NUMBER: _ClassVar[int]
    INICIO_FIELD_NUMBER: _ClassVar[int]
    FIM_FIELD_NUMBER: _ClassVar[int]
    DIAS_FIELD_NUMBER: _ClassVar[int]
    DIAS_ABONO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_FIELD_NUMBER: _ClassVar[int]
    VALOR_FERIAS_FIELD_NUMBER: _ClassVar[int]
    VALOR_TERCO_FIELD_NUMBER: _ClassVar[int]
    VALOR_ABONO_FIELD_NUMBER: _ClassVar[int]
    OBS_FIELD_NUMBER: _ClassVar[int]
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
    aquisitivo_inicio: _timestamp_pb2.Timestamp
    aquisitivo_fim: _timestamp_pb2.Timestamp
    inicio: _timestamp_pb2.Timestamp
    fim: _timestamp_pb2.Timestamp
    dias: int
    dias_abono: int
    situacao: _comum_pb2.SituacaoSolicitacao
    origem: _comum_pb2.OrigemSolicitacao
    valor_ferias: float
    valor_terco: float
    valor_abono: float
    obs: str
    inicio_dia: str
    fim_dia: str
    resposta: str
    respondido_por: str
    respondido_em: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., colaborador_id: _Optional[str] = ..., colaborador_nome: _Optional[str] = ..., aquisitivo_inicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., aquisitivo_fim: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., inicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., fim: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., dias: _Optional[int] = ..., dias_abono: _Optional[int] = ..., situacao: _Optional[_Union[_comum_pb2.SituacaoSolicitacao, str]] = ..., origem: _Optional[_Union[_comum_pb2.OrigemSolicitacao, str]] = ..., valor_ferias: _Optional[float] = ..., valor_terco: _Optional[float] = ..., valor_abono: _Optional[float] = ..., obs: _Optional[str] = ..., inicio_dia: _Optional[str] = ..., fim_dia: _Optional[str] = ..., resposta: _Optional[str] = ..., respondido_por: _Optional[str] = ..., respondido_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CreateFeriasRequest(_message.Message):
    __slots__ = ("ferias",)
    FERIAS_FIELD_NUMBER: _ClassVar[int]
    ferias: Ferias
    def __init__(self, ferias: _Optional[_Union[Ferias, _Mapping]] = ...) -> None: ...

class CreateFeriasResponse(_message.Message):
    __slots__ = ("ferias",)
    FERIAS_FIELD_NUMBER: _ClassVar[int]
    ferias: Ferias
    def __init__(self, ferias: _Optional[_Union[Ferias, _Mapping]] = ...) -> None: ...

class UpdateFeriasRequest(_message.Message):
    __slots__ = ("id", "ferias", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    FERIAS_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    ferias: Ferias
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., ferias: _Optional[_Union[Ferias, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateFeriasResponse(_message.Message):
    __slots__ = ("ferias",)
    FERIAS_FIELD_NUMBER: _ClassVar[int]
    ferias: Ferias
    def __init__(self, ferias: _Optional[_Union[Ferias, _Mapping]] = ...) -> None: ...

class DeleteFeriasRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteFeriasResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetFeriasRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetFeriasResponse(_message.Message):
    __slots__ = ("ferias",)
    FERIAS_FIELD_NUMBER: _ClassVar[int]
    ferias: Ferias
    def __init__(self, ferias: _Optional[_Union[Ferias, _Mapping]] = ...) -> None: ...

class ListFeriasRequest(_message.Message):
    __slots__ = ("ids", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListFeriasResponse(_message.Message):
    __slots__ = ("ferias_list",)
    FERIAS_LIST_FIELD_NUMBER: _ClassVar[int]
    ferias_list: _containers.RepeatedCompositeFieldContainer[Ferias]
    def __init__(self, ferias_list: _Optional[_Iterable[_Union[Ferias, _Mapping]]] = ...) -> None: ...

class AprovarFeriasRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class AprovarFeriasResponse(_message.Message):
    __slots__ = ("ferias",)
    FERIAS_FIELD_NUMBER: _ClassVar[int]
    ferias: Ferias
    def __init__(self, ferias: _Optional[_Union[Ferias, _Mapping]] = ...) -> None: ...

class RecusarFeriasRequest(_message.Message):
    __slots__ = ("id", "motivo")
    ID_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    id: str
    motivo: str
    def __init__(self, id: _Optional[str] = ..., motivo: _Optional[str] = ...) -> None: ...

class RecusarFeriasResponse(_message.Message):
    __slots__ = ("ferias",)
    FERIAS_FIELD_NUMBER: _ClassVar[int]
    ferias: Ferias
    def __init__(self, ferias: _Optional[_Union[Ferias, _Mapping]] = ...) -> None: ...

class CancelarFeriasRequest(_message.Message):
    __slots__ = ("id", "motivo")
    ID_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    id: str
    motivo: str
    def __init__(self, id: _Optional[str] = ..., motivo: _Optional[str] = ...) -> None: ...

class CancelarFeriasResponse(_message.Message):
    __slots__ = ("ferias",)
    FERIAS_FIELD_NUMBER: _ClassVar[int]
    ferias: Ferias
    def __init__(self, ferias: _Optional[_Union[Ferias, _Mapping]] = ...) -> None: ...

class SaldosFeriasRequest(_message.Message):
    __slots__ = ("colaborador_id", "so_com_saldo")
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    SO_COM_SALDO_FIELD_NUMBER: _ClassVar[int]
    colaborador_id: str
    so_com_saldo: bool
    def __init__(self, colaborador_id: _Optional[str] = ..., so_com_saldo: _Optional[bool] = ...) -> None: ...

class SaldosFeriasResponse(_message.Message):
    __slots__ = ("saldos",)
    SALDOS_FIELD_NUMBER: _ClassVar[int]
    saldos: _containers.RepeatedCompositeFieldContainer[SaldoFerias]
    def __init__(self, saldos: _Optional[_Iterable[_Union[SaldoFerias, _Mapping]]] = ...) -> None: ...

class SaldoFerias(_message.Message):
    __slots__ = ("colaborador_id", "colaborador_nome", "aquisitivo_inicio", "aquisitivo_fim", "limite", "dias_direito", "dias_programados", "saldo", "situacao")
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_NOME_FIELD_NUMBER: _ClassVar[int]
    AQUISITIVO_INICIO_FIELD_NUMBER: _ClassVar[int]
    AQUISITIVO_FIM_FIELD_NUMBER: _ClassVar[int]
    LIMITE_FIELD_NUMBER: _ClassVar[int]
    DIAS_DIREITO_FIELD_NUMBER: _ClassVar[int]
    DIAS_PROGRAMADOS_FIELD_NUMBER: _ClassVar[int]
    SALDO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    colaborador_id: str
    colaborador_nome: str
    aquisitivo_inicio: _timestamp_pb2.Timestamp
    aquisitivo_fim: _timestamp_pb2.Timestamp
    limite: _timestamp_pb2.Timestamp
    dias_direito: int
    dias_programados: int
    saldo: int
    situacao: SituacaoPeriodo
    def __init__(self, colaborador_id: _Optional[str] = ..., colaborador_nome: _Optional[str] = ..., aquisitivo_inicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., aquisitivo_fim: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., limite: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., dias_direito: _Optional[int] = ..., dias_programados: _Optional[int] = ..., saldo: _Optional[int] = ..., situacao: _Optional[_Union[SituacaoPeriodo, str]] = ...) -> None: ...
