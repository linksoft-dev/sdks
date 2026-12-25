import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class PainelRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PainelResponse(_message.Message):
    __slots__ = ("colaboradores_ativos", "admissoes_mes", "desligamentos_mes", "salarios", "por_departamento", "por_vinculo", "presentes", "ausentes", "atrasados", "em_ferias", "afastados", "ajustes_pendentes", "ferias_pendentes", "afastamentos_pendentes", "ferias_vencendo", "folhas", "vales_abertos", "vales_saldo")
    COLABORADORES_ATIVOS_FIELD_NUMBER: _ClassVar[int]
    ADMISSOES_MES_FIELD_NUMBER: _ClassVar[int]
    DESLIGAMENTOS_MES_FIELD_NUMBER: _ClassVar[int]
    SALARIOS_FIELD_NUMBER: _ClassVar[int]
    POR_DEPARTAMENTO_FIELD_NUMBER: _ClassVar[int]
    POR_VINCULO_FIELD_NUMBER: _ClassVar[int]
    PRESENTES_FIELD_NUMBER: _ClassVar[int]
    AUSENTES_FIELD_NUMBER: _ClassVar[int]
    ATRASADOS_FIELD_NUMBER: _ClassVar[int]
    EM_FERIAS_FIELD_NUMBER: _ClassVar[int]
    AFASTADOS_FIELD_NUMBER: _ClassVar[int]
    AJUSTES_PENDENTES_FIELD_NUMBER: _ClassVar[int]
    FERIAS_PENDENTES_FIELD_NUMBER: _ClassVar[int]
    AFASTAMENTOS_PENDENTES_FIELD_NUMBER: _ClassVar[int]
    FERIAS_VENCENDO_FIELD_NUMBER: _ClassVar[int]
    FOLHAS_FIELD_NUMBER: _ClassVar[int]
    VALES_ABERTOS_FIELD_NUMBER: _ClassVar[int]
    VALES_SALDO_FIELD_NUMBER: _ClassVar[int]
    colaboradores_ativos: int
    admissoes_mes: int
    desligamentos_mes: int
    salarios: float
    por_departamento: _containers.RepeatedCompositeFieldContainer[GrupoPainel]
    por_vinculo: _containers.RepeatedCompositeFieldContainer[GrupoPainel]
    presentes: int
    ausentes: int
    atrasados: int
    em_ferias: int
    afastados: int
    ajustes_pendentes: int
    ferias_pendentes: int
    afastamentos_pendentes: int
    ferias_vencendo: _containers.RepeatedCompositeFieldContainer[FeriasPainel]
    folhas: _containers.RepeatedCompositeFieldContainer[FolhaPainel]
    vales_abertos: int
    vales_saldo: float
    def __init__(self, colaboradores_ativos: _Optional[int] = ..., admissoes_mes: _Optional[int] = ..., desligamentos_mes: _Optional[int] = ..., salarios: _Optional[float] = ..., por_departamento: _Optional[_Iterable[_Union[GrupoPainel, _Mapping]]] = ..., por_vinculo: _Optional[_Iterable[_Union[GrupoPainel, _Mapping]]] = ..., presentes: _Optional[int] = ..., ausentes: _Optional[int] = ..., atrasados: _Optional[int] = ..., em_ferias: _Optional[int] = ..., afastados: _Optional[int] = ..., ajustes_pendentes: _Optional[int] = ..., ferias_pendentes: _Optional[int] = ..., afastamentos_pendentes: _Optional[int] = ..., ferias_vencendo: _Optional[_Iterable[_Union[FeriasPainel, _Mapping]]] = ..., folhas: _Optional[_Iterable[_Union[FolhaPainel, _Mapping]]] = ..., vales_abertos: _Optional[int] = ..., vales_saldo: _Optional[float] = ...) -> None: ...

class GrupoPainel(_message.Message):
    __slots__ = ("key", "label", "quantidade", "valor")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    QUANTIDADE_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    quantidade: int
    valor: float
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., quantidade: _Optional[int] = ..., valor: _Optional[float] = ...) -> None: ...

class FeriasPainel(_message.Message):
    __slots__ = ("colaborador_id", "colaborador_nome", "limite", "saldo", "vencido")
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_NOME_FIELD_NUMBER: _ClassVar[int]
    LIMITE_FIELD_NUMBER: _ClassVar[int]
    SALDO_FIELD_NUMBER: _ClassVar[int]
    VENCIDO_FIELD_NUMBER: _ClassVar[int]
    colaborador_id: str
    colaborador_nome: str
    limite: _timestamp_pb2.Timestamp
    saldo: int
    vencido: bool
    def __init__(self, colaborador_id: _Optional[str] = ..., colaborador_nome: _Optional[str] = ..., limite: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., saldo: _Optional[int] = ..., vencido: _Optional[bool] = ...) -> None: ...

class FolhaPainel(_message.Message):
    __slots__ = ("folha_id", "competencia", "situacao", "colaboradores", "total_proventos", "total_descontos", "total_liquido")
    FOLHA_ID_FIELD_NUMBER: _ClassVar[int]
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    COLABORADORES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PROVENTOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_DESCONTOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_LIQUIDO_FIELD_NUMBER: _ClassVar[int]
    folha_id: str
    competencia: str
    situacao: str
    colaboradores: int
    total_proventos: float
    total_descontos: float
    total_liquido: float
    def __init__(self, folha_id: _Optional[str] = ..., competencia: _Optional[str] = ..., situacao: _Optional[str] = ..., colaboradores: _Optional[int] = ..., total_proventos: _Optional[float] = ..., total_descontos: _Optional[float] = ..., total_liquido: _Optional[float] = ...) -> None: ...
