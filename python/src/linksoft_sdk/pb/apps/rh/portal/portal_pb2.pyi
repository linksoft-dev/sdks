import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.apps.rh.ponto import ponto_pb2 as _ponto_pb2
from linksoft_sdk.pb.apps.rh.ajusteponto import ajusteponto_pb2 as _ajusteponto_pb2
from linksoft_sdk.pb.apps.rh.ferias import ferias_pb2 as _ferias_pb2
from linksoft_sdk.pb.apps.rh.afastamento import afastamento_pb2 as _afastamento_pb2
from linksoft_sdk.pb.apps.rh.holerite import holerite_pb2 as _holerite_pb2
from linksoft_sdk.pb.apps.rh.vale import vale_pb2 as _vale_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ResumoRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ResumoResponse(_message.Message):
    __slots__ = ("colaborador_id", "nome", "cargo_nome", "departamento_nome", "escala_nome", "data_admissao", "registra_ponto", "ponto_hoje", "andamento", "banco_horas", "banco_saldo_minutos", "ferias_saldo", "holerites_a_assinar", "ajustes_pendentes", "hora")
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    CARGO_NOME_FIELD_NUMBER: _ClassVar[int]
    DEPARTAMENTO_NOME_FIELD_NUMBER: _ClassVar[int]
    ESCALA_NOME_FIELD_NUMBER: _ClassVar[int]
    DATA_ADMISSAO_FIELD_NUMBER: _ClassVar[int]
    REGISTRA_PONTO_FIELD_NUMBER: _ClassVar[int]
    PONTO_HOJE_FIELD_NUMBER: _ClassVar[int]
    ANDAMENTO_FIELD_NUMBER: _ClassVar[int]
    BANCO_HORAS_FIELD_NUMBER: _ClassVar[int]
    BANCO_SALDO_MINUTOS_FIELD_NUMBER: _ClassVar[int]
    FERIAS_SALDO_FIELD_NUMBER: _ClassVar[int]
    HOLERITES_A_ASSINAR_FIELD_NUMBER: _ClassVar[int]
    AJUSTES_PENDENTES_FIELD_NUMBER: _ClassVar[int]
    HORA_FIELD_NUMBER: _ClassVar[int]
    colaborador_id: str
    nome: str
    cargo_nome: str
    departamento_nome: str
    escala_nome: str
    data_admissao: _timestamp_pb2.Timestamp
    registra_ponto: bool
    ponto_hoje: _ponto_pb2.Ponto
    andamento: str
    banco_horas: bool
    banco_saldo_minutos: int
    ferias_saldo: int
    holerites_a_assinar: int
    ajustes_pendentes: int
    hora: str
    def __init__(self, colaborador_id: _Optional[str] = ..., nome: _Optional[str] = ..., cargo_nome: _Optional[str] = ..., departamento_nome: _Optional[str] = ..., escala_nome: _Optional[str] = ..., data_admissao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., registra_ponto: _Optional[bool] = ..., ponto_hoje: _Optional[_Union[_ponto_pb2.Ponto, _Mapping]] = ..., andamento: _Optional[str] = ..., banco_horas: _Optional[bool] = ..., banco_saldo_minutos: _Optional[int] = ..., ferias_saldo: _Optional[int] = ..., holerites_a_assinar: _Optional[int] = ..., ajustes_pendentes: _Optional[int] = ..., hora: _Optional[str] = ...) -> None: ...

class RegistrarPontoRequest(_message.Message):
    __slots__ = ("latitude", "longitude")
    LATITUDE_FIELD_NUMBER: _ClassVar[int]
    LONGITUDE_FIELD_NUMBER: _ClassVar[int]
    latitude: float
    longitude: float
    def __init__(self, latitude: _Optional[float] = ..., longitude: _Optional[float] = ...) -> None: ...

class RegistrarPontoResponse(_message.Message):
    __slots__ = ("ponto", "hora")
    PONTO_FIELD_NUMBER: _ClassVar[int]
    HORA_FIELD_NUMBER: _ClassVar[int]
    ponto: _ponto_pb2.Ponto
    hora: str
    def __init__(self, ponto: _Optional[_Union[_ponto_pb2.Ponto, _Mapping]] = ..., hora: _Optional[str] = ...) -> None: ...

class EspelhoRequest(_message.Message):
    __slots__ = ("competencia",)
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    competencia: str
    def __init__(self, competencia: _Optional[str] = ...) -> None: ...

class EspelhoResponse(_message.Message):
    __slots__ = ("espelho",)
    ESPELHO_FIELD_NUMBER: _ClassVar[int]
    espelho: _ponto_pb2.Espelho
    def __init__(self, espelho: _Optional[_Union[_ponto_pb2.Espelho, _Mapping]] = ...) -> None: ...

class AjustesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AjustesResponse(_message.Message):
    __slots__ = ("ajustes",)
    AJUSTES_FIELD_NUMBER: _ClassVar[int]
    ajustes: _containers.RepeatedCompositeFieldContainer[_ajusteponto_pb2.AjustePonto]
    def __init__(self, ajustes: _Optional[_Iterable[_Union[_ajusteponto_pb2.AjustePonto, _Mapping]]] = ...) -> None: ...

class SolicitarAjusteRequest(_message.Message):
    __slots__ = ("dia", "horarios", "motivo")
    DIA_FIELD_NUMBER: _ClassVar[int]
    HORARIOS_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    dia: str
    horarios: _containers.RepeatedScalarFieldContainer[str]
    motivo: str
    def __init__(self, dia: _Optional[str] = ..., horarios: _Optional[_Iterable[str]] = ..., motivo: _Optional[str] = ...) -> None: ...

class SolicitarAjusteResponse(_message.Message):
    __slots__ = ("ajuste",)
    AJUSTE_FIELD_NUMBER: _ClassVar[int]
    ajuste: _ajusteponto_pb2.AjustePonto
    def __init__(self, ajuste: _Optional[_Union[_ajusteponto_pb2.AjustePonto, _Mapping]] = ...) -> None: ...

class FeriasRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FeriasResponse(_message.Message):
    __slots__ = ("saldos", "ferias")
    SALDOS_FIELD_NUMBER: _ClassVar[int]
    FERIAS_FIELD_NUMBER: _ClassVar[int]
    saldos: _containers.RepeatedCompositeFieldContainer[_ferias_pb2.SaldoFerias]
    ferias: _containers.RepeatedCompositeFieldContainer[_ferias_pb2.Ferias]
    def __init__(self, saldos: _Optional[_Iterable[_Union[_ferias_pb2.SaldoFerias, _Mapping]]] = ..., ferias: _Optional[_Iterable[_Union[_ferias_pb2.Ferias, _Mapping]]] = ...) -> None: ...

class SolicitarFeriasRequest(_message.Message):
    __slots__ = ("inicio", "dias", "dias_abono", "obs")
    INICIO_FIELD_NUMBER: _ClassVar[int]
    DIAS_FIELD_NUMBER: _ClassVar[int]
    DIAS_ABONO_FIELD_NUMBER: _ClassVar[int]
    OBS_FIELD_NUMBER: _ClassVar[int]
    inicio: _timestamp_pb2.Timestamp
    dias: int
    dias_abono: int
    obs: str
    def __init__(self, inicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., dias: _Optional[int] = ..., dias_abono: _Optional[int] = ..., obs: _Optional[str] = ...) -> None: ...

class SolicitarFeriasResponse(_message.Message):
    __slots__ = ("ferias",)
    FERIAS_FIELD_NUMBER: _ClassVar[int]
    ferias: _ferias_pb2.Ferias
    def __init__(self, ferias: _Optional[_Union[_ferias_pb2.Ferias, _Mapping]] = ...) -> None: ...

class AfastamentosRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AfastamentosResponse(_message.Message):
    __slots__ = ("afastamentos",)
    AFASTAMENTOS_FIELD_NUMBER: _ClassVar[int]
    afastamentos: _containers.RepeatedCompositeFieldContainer[_afastamento_pb2.Afastamento]
    def __init__(self, afastamentos: _Optional[_Iterable[_Union[_afastamento_pb2.Afastamento, _Mapping]]] = ...) -> None: ...

class EnviarAtestadoRequest(_message.Message):
    __slots__ = ("tipo", "inicio", "fim", "hora_inicio", "hora_fim", "profissional", "registro_profissional", "obs")
    TIPO_FIELD_NUMBER: _ClassVar[int]
    INICIO_FIELD_NUMBER: _ClassVar[int]
    FIM_FIELD_NUMBER: _ClassVar[int]
    HORA_INICIO_FIELD_NUMBER: _ClassVar[int]
    HORA_FIM_FIELD_NUMBER: _ClassVar[int]
    PROFISSIONAL_FIELD_NUMBER: _ClassVar[int]
    REGISTRO_PROFISSIONAL_FIELD_NUMBER: _ClassVar[int]
    OBS_FIELD_NUMBER: _ClassVar[int]
    tipo: _afastamento_pb2.TipoAfastamento
    inicio: _timestamp_pb2.Timestamp
    fim: _timestamp_pb2.Timestamp
    hora_inicio: str
    hora_fim: str
    profissional: str
    registro_profissional: str
    obs: str
    def __init__(self, tipo: _Optional[_Union[_afastamento_pb2.TipoAfastamento, str]] = ..., inicio: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., fim: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., hora_inicio: _Optional[str] = ..., hora_fim: _Optional[str] = ..., profissional: _Optional[str] = ..., registro_profissional: _Optional[str] = ..., obs: _Optional[str] = ...) -> None: ...

class EnviarAtestadoResponse(_message.Message):
    __slots__ = ("afastamento",)
    AFASTAMENTO_FIELD_NUMBER: _ClassVar[int]
    afastamento: _afastamento_pb2.Afastamento
    def __init__(self, afastamento: _Optional[_Union[_afastamento_pb2.Afastamento, _Mapping]] = ...) -> None: ...

class HoleritesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class HoleritesResponse(_message.Message):
    __slots__ = ("holerites",)
    HOLERITES_FIELD_NUMBER: _ClassVar[int]
    holerites: _containers.RepeatedCompositeFieldContainer[_holerite_pb2.Holerite]
    def __init__(self, holerites: _Optional[_Iterable[_Union[_holerite_pb2.Holerite, _Mapping]]] = ...) -> None: ...

class AssinarHoleriteRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class AssinarHoleriteResponse(_message.Message):
    __slots__ = ("holerite",)
    HOLERITE_FIELD_NUMBER: _ClassVar[int]
    holerite: _holerite_pb2.Holerite
    def __init__(self, holerite: _Optional[_Union[_holerite_pb2.Holerite, _Mapping]] = ...) -> None: ...

class ValesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ValesResponse(_message.Message):
    __slots__ = ("vales",)
    VALES_FIELD_NUMBER: _ClassVar[int]
    vales: _containers.RepeatedCompositeFieldContainer[_vale_pb2.Vale]
    def __init__(self, vales: _Optional[_Iterable[_Union[_vale_pb2.Vale, _Mapping]]] = ...) -> None: ...
