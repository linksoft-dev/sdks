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

class SituacaoFolha(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_FOLHA_UNSPECIFIED: _ClassVar[SituacaoFolha]
    SITUACAO_FOLHA_ABERTA: _ClassVar[SituacaoFolha]
    SITUACAO_FOLHA_EM_CONFERENCIA: _ClassVar[SituacaoFolha]
    SITUACAO_FOLHA_FECHADA: _ClassVar[SituacaoFolha]
    SITUACAO_FOLHA_PAGA: _ClassVar[SituacaoFolha]
SITUACAO_FOLHA_UNSPECIFIED: SituacaoFolha
SITUACAO_FOLHA_ABERTA: SituacaoFolha
SITUACAO_FOLHA_EM_CONFERENCIA: SituacaoFolha
SITUACAO_FOLHA_FECHADA: SituacaoFolha
SITUACAO_FOLHA_PAGA: SituacaoFolha

class Folha(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "competencia", "tipo", "descricao", "data_pagamento", "situacao", "colaboradores", "total_proventos", "total_descontos", "total_liquido", "total_encargos", "contas_geradas", "contas_quitadas", "holerites_assinados", "fechada_em", "fechada_por")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    DATA_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    COLABORADORES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PROVENTOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_DESCONTOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_LIQUIDO_FIELD_NUMBER: _ClassVar[int]
    TOTAL_ENCARGOS_FIELD_NUMBER: _ClassVar[int]
    CONTAS_GERADAS_FIELD_NUMBER: _ClassVar[int]
    CONTAS_QUITADAS_FIELD_NUMBER: _ClassVar[int]
    HOLERITES_ASSINADOS_FIELD_NUMBER: _ClassVar[int]
    FECHADA_EM_FIELD_NUMBER: _ClassVar[int]
    FECHADA_POR_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    fields: _metadata_pb2.BasicFields
    competencia: str
    tipo: _comum_pb2.TipoFolha
    descricao: str
    data_pagamento: _timestamp_pb2.Timestamp
    situacao: SituacaoFolha
    colaboradores: int
    total_proventos: float
    total_descontos: float
    total_liquido: float
    total_encargos: float
    contas_geradas: int
    contas_quitadas: int
    holerites_assinados: int
    fechada_em: _timestamp_pb2.Timestamp
    fechada_por: str
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., competencia: _Optional[str] = ..., tipo: _Optional[_Union[_comum_pb2.TipoFolha, str]] = ..., descricao: _Optional[str] = ..., data_pagamento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., situacao: _Optional[_Union[SituacaoFolha, str]] = ..., colaboradores: _Optional[int] = ..., total_proventos: _Optional[float] = ..., total_descontos: _Optional[float] = ..., total_liquido: _Optional[float] = ..., total_encargos: _Optional[float] = ..., contas_geradas: _Optional[int] = ..., contas_quitadas: _Optional[int] = ..., holerites_assinados: _Optional[int] = ..., fechada_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., fechada_por: _Optional[str] = ...) -> None: ...

class CreateFolhaRequest(_message.Message):
    __slots__ = ("folha",)
    FOLHA_FIELD_NUMBER: _ClassVar[int]
    folha: Folha
    def __init__(self, folha: _Optional[_Union[Folha, _Mapping]] = ...) -> None: ...

class CreateFolhaResponse(_message.Message):
    __slots__ = ("folha",)
    FOLHA_FIELD_NUMBER: _ClassVar[int]
    folha: Folha
    def __init__(self, folha: _Optional[_Union[Folha, _Mapping]] = ...) -> None: ...

class UpdateFolhaRequest(_message.Message):
    __slots__ = ("id", "folha", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    FOLHA_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    folha: Folha
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., folha: _Optional[_Union[Folha, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateFolhaResponse(_message.Message):
    __slots__ = ("folha",)
    FOLHA_FIELD_NUMBER: _ClassVar[int]
    folha: Folha
    def __init__(self, folha: _Optional[_Union[Folha, _Mapping]] = ...) -> None: ...

class DeleteFolhaRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteFolhaResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetFolhaRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetFolhaResponse(_message.Message):
    __slots__ = ("folha",)
    FOLHA_FIELD_NUMBER: _ClassVar[int]
    folha: Folha
    def __init__(self, folha: _Optional[_Union[Folha, _Mapping]] = ...) -> None: ...

class ListFolhaRequest(_message.Message):
    __slots__ = ("ids", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListFolhaResponse(_message.Message):
    __slots__ = ("folha_list",)
    FOLHA_LIST_FIELD_NUMBER: _ClassVar[int]
    folha_list: _containers.RepeatedCompositeFieldContainer[Folha]
    def __init__(self, folha_list: _Optional[_Iterable[_Union[Folha, _Mapping]]] = ...) -> None: ...

class RecalcularFolhaRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class RecalcularFolhaResponse(_message.Message):
    __slots__ = ("folha",)
    FOLHA_FIELD_NUMBER: _ClassVar[int]
    folha: Folha
    def __init__(self, folha: _Optional[_Union[Folha, _Mapping]] = ...) -> None: ...

class ConferirFolhaRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ConferirFolhaResponse(_message.Message):
    __slots__ = ("folha",)
    FOLHA_FIELD_NUMBER: _ClassVar[int]
    folha: Folha
    def __init__(self, folha: _Optional[_Union[Folha, _Mapping]] = ...) -> None: ...

class FecharFolhaRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class FecharFolhaResponse(_message.Message):
    __slots__ = ("folha",)
    FOLHA_FIELD_NUMBER: _ClassVar[int]
    folha: Folha
    def __init__(self, folha: _Optional[_Union[Folha, _Mapping]] = ...) -> None: ...

class ReabrirFolhaRequest(_message.Message):
    __slots__ = ("id", "motivo")
    ID_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    id: str
    motivo: str
    def __init__(self, id: _Optional[str] = ..., motivo: _Optional[str] = ...) -> None: ...

class ReabrirFolhaResponse(_message.Message):
    __slots__ = ("folha",)
    FOLHA_FIELD_NUMBER: _ClassVar[int]
    folha: Folha
    def __init__(self, folha: _Optional[_Union[Folha, _Mapping]] = ...) -> None: ...

class ImportarEncargosRequest(_message.Message):
    __slots__ = ("id", "encargos")
    ID_FIELD_NUMBER: _ClassVar[int]
    ENCARGOS_FIELD_NUMBER: _ClassVar[int]
    id: str
    encargos: _containers.RepeatedCompositeFieldContainer[EncargoColaborador]
    def __init__(self, id: _Optional[str] = ..., encargos: _Optional[_Iterable[_Union[EncargoColaborador, _Mapping]]] = ...) -> None: ...

class EncargoColaborador(_message.Message):
    __slots__ = ("cpf", "matricula", "inss", "irrf", "fgts")
    CPF_FIELD_NUMBER: _ClassVar[int]
    MATRICULA_FIELD_NUMBER: _ClassVar[int]
    INSS_FIELD_NUMBER: _ClassVar[int]
    IRRF_FIELD_NUMBER: _ClassVar[int]
    FGTS_FIELD_NUMBER: _ClassVar[int]
    cpf: str
    matricula: str
    inss: float
    irrf: float
    fgts: float
    def __init__(self, cpf: _Optional[str] = ..., matricula: _Optional[str] = ..., inss: _Optional[float] = ..., irrf: _Optional[float] = ..., fgts: _Optional[float] = ...) -> None: ...

class ImportarEncargosResponse(_message.Message):
    __slots__ = ("folha", "atualizados", "nao_encontrados")
    FOLHA_FIELD_NUMBER: _ClassVar[int]
    ATUALIZADOS_FIELD_NUMBER: _ClassVar[int]
    NAO_ENCONTRADOS_FIELD_NUMBER: _ClassVar[int]
    folha: Folha
    atualizados: int
    nao_encontrados: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, folha: _Optional[_Union[Folha, _Mapping]] = ..., atualizados: _Optional[int] = ..., nao_encontrados: _Optional[_Iterable[str]] = ...) -> None: ...

class ExportarFolhaRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ExportarFolhaResponse(_message.Message):
    __slots__ = ("file_name", "content")
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    file_name: str
    content: str
    def __init__(self, file_name: _Optional[str] = ..., content: _Optional[str] = ...) -> None: ...
