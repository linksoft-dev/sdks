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

class SituacaoPonto(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_PONTO_UNSPECIFIED: _ClassVar[SituacaoPonto]
    SITUACAO_PONTO_NORMAL: _ClassVar[SituacaoPonto]
    SITUACAO_PONTO_INCOMPLETO: _ClassVar[SituacaoPonto]
    SITUACAO_PONTO_FALTA: _ClassVar[SituacaoPonto]
    SITUACAO_PONTO_FOLGA: _ClassVar[SituacaoPonto]
    SITUACAO_PONTO_FERIADO: _ClassVar[SituacaoPonto]
    SITUACAO_PONTO_FERIAS: _ClassVar[SituacaoPonto]
    SITUACAO_PONTO_AFASTAMENTO: _ClassVar[SituacaoPonto]
    SITUACAO_PONTO_ABONADO: _ClassVar[SituacaoPonto]
    SITUACAO_PONTO_AGUARDANDO: _ClassVar[SituacaoPonto]

class OrigemMarcacao(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ORIGEM_MARCACAO_UNSPECIFIED: _ClassVar[OrigemMarcacao]
    ORIGEM_MARCACAO_PORTAL: _ClassVar[OrigemMarcacao]
    ORIGEM_MARCACAO_MANUAL: _ClassVar[OrigemMarcacao]
    ORIGEM_MARCACAO_AJUSTE: _ClassVar[OrigemMarcacao]
SITUACAO_PONTO_UNSPECIFIED: SituacaoPonto
SITUACAO_PONTO_NORMAL: SituacaoPonto
SITUACAO_PONTO_INCOMPLETO: SituacaoPonto
SITUACAO_PONTO_FALTA: SituacaoPonto
SITUACAO_PONTO_FOLGA: SituacaoPonto
SITUACAO_PONTO_FERIADO: SituacaoPonto
SITUACAO_PONTO_FERIAS: SituacaoPonto
SITUACAO_PONTO_AFASTAMENTO: SituacaoPonto
SITUACAO_PONTO_ABONADO: SituacaoPonto
SITUACAO_PONTO_AGUARDANDO: SituacaoPonto
ORIGEM_MARCACAO_UNSPECIFIED: OrigemMarcacao
ORIGEM_MARCACAO_PORTAL: OrigemMarcacao
ORIGEM_MARCACAO_MANUAL: OrigemMarcacao
ORIGEM_MARCACAO_AJUSTE: OrigemMarcacao

class Ponto(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "colaborador_id", "colaborador_nome", "dia", "competencia", "marcacoes", "jornada", "situacao", "previsto_minutos", "trabalhado_minutos", "extra_minutos", "extra100_minutos", "falta_minutos", "noturno_minutos", "abonado", "abono_motivo", "obs", "ausencia")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_NOME_FIELD_NUMBER: _ClassVar[int]
    DIA_FIELD_NUMBER: _ClassVar[int]
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    MARCACOES_FIELD_NUMBER: _ClassVar[int]
    JORNADA_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    PREVISTO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    TRABALHADO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    EXTRA_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    EXTRA100_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    FALTA_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    NOTURNO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    ABONADO_FIELD_NUMBER: _ClassVar[int]
    ABONO_MOTIVO_FIELD_NUMBER: _ClassVar[int]
    OBS_FIELD_NUMBER: _ClassVar[int]
    AUSENCIA_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    fields: _metadata_pb2.BasicFields
    colaborador_id: str
    colaborador_nome: str
    dia: str
    competencia: str
    marcacoes: _containers.RepeatedCompositeFieldContainer[Marcacao]
    jornada: JornadaPrevista
    situacao: SituacaoPonto
    previsto_minutos: int
    trabalhado_minutos: int
    extra_minutos: int
    extra100_minutos: int
    falta_minutos: int
    noturno_minutos: int
    abonado: bool
    abono_motivo: str
    obs: str
    ausencia: str
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., colaborador_id: _Optional[str] = ..., colaborador_nome: _Optional[str] = ..., dia: _Optional[str] = ..., competencia: _Optional[str] = ..., marcacoes: _Optional[_Iterable[_Union[Marcacao, _Mapping]]] = ..., jornada: _Optional[_Union[JornadaPrevista, _Mapping]] = ..., situacao: _Optional[_Union[SituacaoPonto, str]] = ..., previsto_minutos: _Optional[int] = ..., trabalhado_minutos: _Optional[int] = ..., extra_minutos: _Optional[int] = ..., extra100_minutos: _Optional[int] = ..., falta_minutos: _Optional[int] = ..., noturno_minutos: _Optional[int] = ..., abonado: _Optional[bool] = ..., abono_motivo: _Optional[str] = ..., obs: _Optional[str] = ..., ausencia: _Optional[str] = ...) -> None: ...

class Marcacao(_message.Message):
    __slots__ = ("id", "hora", "origem", "registrada_em", "user_name", "latitude", "longitude", "ajuste_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    HORA_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_FIELD_NUMBER: _ClassVar[int]
    REGISTRADA_EM_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    LATITUDE_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_FIELD_NUMBER: _ClassVar[int]
    AJUSTE_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    hora: str
    origem: OrigemMarcacao
    registrada_em: _timestamp_pb2.Timestamp
    user_name: str
    latitude: float
    longitude: float
    ajuste_id: str
    def __init__(self, id: _Optional[str] = ..., hora: _Optional[str] = ..., origem: _Optional[_Union[OrigemMarcacao, str]] = ..., registrada_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_name: _Optional[str] = ..., latitude: _Optional[float] = ..., longitude: _Optional[float] = ..., ajuste_id: _Optional[str] = ...) -> None: ...

class JornadaPrevista(_message.Message):
    __slots__ = ("escala_id", "escala_nome", "entrada", "saida_intervalo", "retorno_intervalo", "saida", "minutos", "tolerancia_minutos")
    ESCALA_ID_FIELD_NUMBER: _ClassVar[int]
    ESCALA_NOME_FIELD_NUMBER: _ClassVar[int]
    ENTRADA_FIELD_NUMBER: _ClassVar[int]
    SAIDA_INTERVALO_FIELD_NUMBER: _ClassVar[int]
    RETORNO_INTERVALO_FIELD_NUMBER: _ClassVar[int]
    SAIDA_FIELD_NUMBER: _ClassVar[int]
    MINUTOS_FIELD_NUMBER: _ClassVar[int]
    TOLERANCIA_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    escala_id: str
    escala_nome: str
    entrada: str
    saida_intervalo: str
    retorno_intervalo: str
    saida: str
    minutos: int
    tolerancia_minutos: int
    def __init__(self, escala_id: _Optional[str] = ..., escala_nome: _Optional[str] = ..., entrada: _Optional[str] = ..., saida_intervalo: _Optional[str] = ..., retorno_intervalo: _Optional[str] = ..., saida: _Optional[str] = ..., minutos: _Optional[int] = ..., tolerancia_minutos: _Optional[int] = ...) -> None: ...

class CreatePontoRequest(_message.Message):
    __slots__ = ("ponto",)
    PONTO_FIELD_NUMBER: _ClassVar[int]
    ponto: Ponto
    def __init__(self, ponto: _Optional[_Union[Ponto, _Mapping]] = ...) -> None: ...

class CreatePontoResponse(_message.Message):
    __slots__ = ("ponto",)
    PONTO_FIELD_NUMBER: _ClassVar[int]
    ponto: Ponto
    def __init__(self, ponto: _Optional[_Union[Ponto, _Mapping]] = ...) -> None: ...

class UpdatePontoRequest(_message.Message):
    __slots__ = ("id", "ponto", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    PONTO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    ponto: Ponto
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., ponto: _Optional[_Union[Ponto, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdatePontoResponse(_message.Message):
    __slots__ = ("ponto",)
    PONTO_FIELD_NUMBER: _ClassVar[int]
    ponto: Ponto
    def __init__(self, ponto: _Optional[_Union[Ponto, _Mapping]] = ...) -> None: ...

class DeletePontoRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeletePontoResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetPontoRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetPontoResponse(_message.Message):
    __slots__ = ("ponto",)
    PONTO_FIELD_NUMBER: _ClassVar[int]
    ponto: Ponto
    def __init__(self, ponto: _Optional[_Union[Ponto, _Mapping]] = ...) -> None: ...

class ListPontoRequest(_message.Message):
    __slots__ = ("ids", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListPontoResponse(_message.Message):
    __slots__ = ("ponto_list",)
    PONTO_LIST_FIELD_NUMBER: _ClassVar[int]
    ponto_list: _containers.RepeatedCompositeFieldContainer[Ponto]
    def __init__(self, ponto_list: _Optional[_Iterable[_Union[Ponto, _Mapping]]] = ...) -> None: ...

class RegistrarPontoRequest(_message.Message):
    __slots__ = ("colaborador_id", "latitude", "longitude", "origem")
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    LATITUDE_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_FIELD_NUMBER: _ClassVar[int]
    colaborador_id: str
    latitude: float
    longitude: float
    origem: OrigemMarcacao
    def __init__(self, colaborador_id: _Optional[str] = ..., latitude: _Optional[float] = ..., longitude: _Optional[float] = ..., origem: _Optional[_Union[OrigemMarcacao, str]] = ...) -> None: ...

class RegistrarPontoResponse(_message.Message):
    __slots__ = ("ponto", "hora")
    PONTO_FIELD_NUMBER: _ClassVar[int]
    HORA_FIELD_NUMBER: _ClassVar[int]
    ponto: Ponto
    hora: str
    def __init__(self, ponto: _Optional[_Union[Ponto, _Mapping]] = ..., hora: _Optional[str] = ...) -> None: ...

class DiaPontoRequest(_message.Message):
    __slots__ = ("dia", "departamento_id")
    DIA_FIELD_NUMBER: _ClassVar[int]
    DEPARTAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    dia: str
    departamento_id: str
    def __init__(self, dia: _Optional[str] = ..., departamento_id: _Optional[str] = ...) -> None: ...

class DiaPontoResponse(_message.Message):
    __slots__ = ("dia", "linhas", "total", "presentes", "ausentes", "atrasados", "dispensados", "incompletos")
    DIA_FIELD_NUMBER: _ClassVar[int]
    LINHAS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    PRESENTES_FIELD_NUMBER: _ClassVar[int]
    AUSENTES_FIELD_NUMBER: _ClassVar[int]
    ATRASADOS_FIELD_NUMBER: _ClassVar[int]
    DISPENSADOS_FIELD_NUMBER: _ClassVar[int]
    INCOMPLETOS_FIELD_NUMBER: _ClassVar[int]
    dia: str
    linhas: _containers.RepeatedCompositeFieldContainer[LinhaDia]
    total: int
    presentes: int
    ausentes: int
    atrasados: int
    dispensados: int
    incompletos: int
    def __init__(self, dia: _Optional[str] = ..., linhas: _Optional[_Iterable[_Union[LinhaDia, _Mapping]]] = ..., total: _Optional[int] = ..., presentes: _Optional[int] = ..., ausentes: _Optional[int] = ..., atrasados: _Optional[int] = ..., dispensados: _Optional[int] = ..., incompletos: _Optional[int] = ...) -> None: ...

class LinhaDia(_message.Message):
    __slots__ = ("colaborador_id", "colaborador_nome", "cargo_nome", "departamento_nome", "ponto", "andamento", "atraso_minutos")
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_NOME_FIELD_NUMBER: _ClassVar[int]
    CARGO_NOME_FIELD_NUMBER: _ClassVar[int]
    DEPARTAMENTO_NOME_FIELD_NUMBER: _ClassVar[int]
    PONTO_FIELD_NUMBER: _ClassVar[int]
    ANDAMENTO_FIELD_NUMBER: _ClassVar[int]
    ATRASO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    colaborador_id: str
    colaborador_nome: str
    cargo_nome: str
    departamento_nome: str
    ponto: Ponto
    andamento: str
    atraso_minutos: int
    def __init__(self, colaborador_id: _Optional[str] = ..., colaborador_nome: _Optional[str] = ..., cargo_nome: _Optional[str] = ..., departamento_nome: _Optional[str] = ..., ponto: _Optional[_Union[Ponto, _Mapping]] = ..., andamento: _Optional[str] = ..., atraso_minutos: _Optional[int] = ...) -> None: ...

class EspelhoPontoRequest(_message.Message):
    __slots__ = ("colaborador_id", "competencia")
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    colaborador_id: str
    competencia: str
    def __init__(self, colaborador_id: _Optional[str] = ..., competencia: _Optional[str] = ...) -> None: ...

class EspelhoPontoResponse(_message.Message):
    __slots__ = ("espelho",)
    ESPELHO_FIELD_NUMBER: _ClassVar[int]
    espelho: Espelho
    def __init__(self, espelho: _Optional[_Union[Espelho, _Mapping]] = ...) -> None: ...

class Espelho(_message.Message):
    __slots__ = ("id", "created_at", "colaborador_id", "colaborador_nome", "cargo_nome", "departamento_nome", "competencia", "dias", "previsto_minutos", "trabalhado_minutos", "extra_minutos", "extra100_minutos", "falta_minutos", "noturno_minutos", "faltas", "dias_trabalhados", "dias_incompletos", "banco_horas", "banco_minutos", "banco_anterior_minutos", "banco_saldo_minutos", "fechado", "fechado_em", "fechado_por", "falta_dias_minutos", "afastamento_dias", "afastamento_minutos", "dias_previstos", "dias_ferias")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_NOME_FIELD_NUMBER: _ClassVar[int]
    CARGO_NOME_FIELD_NUMBER: _ClassVar[int]
    DEPARTAMENTO_NOME_FIELD_NUMBER: _ClassVar[int]
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    DIAS_FIELD_NUMBER: _ClassVar[int]
    PREVISTO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    TRABALHADO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    EXTRA_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    EXTRA100_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    FALTA_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    NOTURNO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    FALTAS_FIELD_NUMBER: _ClassVar[int]
    DIAS_TRABALHADOS_FIELD_NUMBER: _ClassVar[int]
    DIAS_INCOMPLETOS_FIELD_NUMBER: _ClassVar[int]
    BANCO_HORAS_FIELD_NUMBER: _ClassVar[int]
    BANCO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    BANCO_ANTERIOR_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    BANCO_SALDO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    FECHADO_FIELD_NUMBER: _ClassVar[int]
    FECHADO_EM_FIELD_NUMBER: _ClassVar[int]
    FECHADO_POR_FIELD_NUMBER: _ClassVar[int]
    FALTA_DIAS_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    AFASTAMENTO_DIAS_FIELD_NUMBER: _ClassVar[int]
    AFASTAMENTO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    DIAS_PREVISTOS_FIELD_NUMBER: _ClassVar[int]
    DIAS_FERIAS_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    colaborador_id: str
    colaborador_nome: str
    cargo_nome: str
    departamento_nome: str
    competencia: str
    dias: _containers.RepeatedCompositeFieldContainer[Ponto]
    previsto_minutos: int
    trabalhado_minutos: int
    extra_minutos: int
    extra100_minutos: int
    falta_minutos: int
    noturno_minutos: int
    faltas: int
    dias_trabalhados: int
    dias_incompletos: int
    banco_horas: bool
    banco_minutos: int
    banco_anterior_minutos: int
    banco_saldo_minutos: int
    fechado: bool
    fechado_em: _timestamp_pb2.Timestamp
    fechado_por: str
    falta_dias_minutos: int
    afastamento_dias: int
    afastamento_minutos: int
    dias_previstos: int
    dias_ferias: int
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., colaborador_id: _Optional[str] = ..., colaborador_nome: _Optional[str] = ..., cargo_nome: _Optional[str] = ..., departamento_nome: _Optional[str] = ..., competencia: _Optional[str] = ..., dias: _Optional[_Iterable[_Union[Ponto, _Mapping]]] = ..., previsto_minutos: _Optional[int] = ..., trabalhado_minutos: _Optional[int] = ..., extra_minutos: _Optional[int] = ..., extra100_minutos: _Optional[int] = ..., falta_minutos: _Optional[int] = ..., noturno_minutos: _Optional[int] = ..., faltas: _Optional[int] = ..., dias_trabalhados: _Optional[int] = ..., dias_incompletos: _Optional[int] = ..., banco_horas: _Optional[bool] = ..., banco_minutos: _Optional[int] = ..., banco_anterior_minutos: _Optional[int] = ..., banco_saldo_minutos: _Optional[int] = ..., fechado: _Optional[bool] = ..., fechado_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., fechado_por: _Optional[str] = ..., falta_dias_minutos: _Optional[int] = ..., afastamento_dias: _Optional[int] = ..., afastamento_minutos: _Optional[int] = ..., dias_previstos: _Optional[int] = ..., dias_ferias: _Optional[int] = ...) -> None: ...

class EspelhosPontoRequest(_message.Message):
    __slots__ = ("competencia", "departamento_id")
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    DEPARTAMENTO_ID_FIELD_NUMBER: _ClassVar[int]
    competencia: str
    departamento_id: str
    def __init__(self, competencia: _Optional[str] = ..., departamento_id: _Optional[str] = ...) -> None: ...

class EspelhosPontoResponse(_message.Message):
    __slots__ = ("competencia", "espelhos")
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    ESPELHOS_FIELD_NUMBER: _ClassVar[int]
    competencia: str
    espelhos: _containers.RepeatedCompositeFieldContainer[Espelho]
    def __init__(self, competencia: _Optional[str] = ..., espelhos: _Optional[_Iterable[_Union[Espelho, _Mapping]]] = ...) -> None: ...

class FecharEspelhoRequest(_message.Message):
    __slots__ = ("competencia", "colaborador_ids")
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_IDS_FIELD_NUMBER: _ClassVar[int]
    competencia: str
    colaborador_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, competencia: _Optional[str] = ..., colaborador_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class FecharEspelhoResponse(_message.Message):
    __slots__ = ("fechados", "pendencias")
    FECHADOS_FIELD_NUMBER: _ClassVar[int]
    PENDENCIAS_FIELD_NUMBER: _ClassVar[int]
    fechados: int
    pendencias: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, fechados: _Optional[int] = ..., pendencias: _Optional[_Iterable[str]] = ...) -> None: ...

class ReabrirEspelhoRequest(_message.Message):
    __slots__ = ("competencia", "colaborador_id")
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    competencia: str
    colaborador_id: str
    def __init__(self, competencia: _Optional[str] = ..., colaborador_id: _Optional[str] = ...) -> None: ...

class ReabrirEspelhoResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
