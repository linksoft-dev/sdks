import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from linksoft_sdk.pb.apps.rh.comum import comum_pb2 as _comum_pb2
from linksoft_sdk.pb.apps.rh.eventofolha import eventofolha_pb2 as _eventofolha_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class OrigemLancamento(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ORIGEM_LANCAMENTO_UNSPECIFIED: _ClassVar[OrigemLancamento]
    ORIGEM_LANCAMENTO_AUTOMATICO: _ClassVar[OrigemLancamento]
    ORIGEM_LANCAMENTO_FIXO: _ClassVar[OrigemLancamento]
    ORIGEM_LANCAMENTO_MANUAL: _ClassVar[OrigemLancamento]
    ORIGEM_LANCAMENTO_IMPORTADO: _ClassVar[OrigemLancamento]
ORIGEM_LANCAMENTO_UNSPECIFIED: OrigemLancamento
ORIGEM_LANCAMENTO_AUTOMATICO: OrigemLancamento
ORIGEM_LANCAMENTO_FIXO: OrigemLancamento
ORIGEM_LANCAMENTO_MANUAL: OrigemLancamento
ORIGEM_LANCAMENTO_IMPORTADO: OrigemLancamento

class Holerite(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "folha_id", "competencia", "tipo", "colaborador_id", "colaborador_nome", "matricula", "pessoa_id", "pessoa_cpf", "cargo_nome", "departamento_nome", "centro_custo_id", "centro_custo_nome", "salario_base", "lancamentos", "total_proventos", "total_descontos", "liquido", "data_pagamento", "fechado", "conta_pagar_id", "assinado_em", "assinado_ip", "obs")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    FOLHA_ID_FIELD_NUMBER: _ClassVar[int]
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_NOME_FIELD_NUMBER: _ClassVar[int]
    MATRICULA_FIELD_NUMBER: _ClassVar[int]
    PESSOA_ID_FIELD_NUMBER: _ClassVar[int]
    PESSOA_CPF_FIELD_NUMBER: _ClassVar[int]
    CARGO_NOME_FIELD_NUMBER: _ClassVar[int]
    DEPARTAMENTO_NOME_FIELD_NUMBER: _ClassVar[int]
    CENTRO_CUSTO_ID_FIELD_NUMBER: _ClassVar[int]
    CENTRO_CUSTO_NOME_FIELD_NUMBER: _ClassVar[int]
    SALARIO_BASE_FIELD_NUMBER: _ClassVar[int]
    LANCAMENTOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PROVENTOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_DESCONTOS_FIELD_NUMBER: _ClassVar[int]
    LIQUIDO_FIELD_NUMBER: _ClassVar[int]
    DATA_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    FECHADO_FIELD_NUMBER: _ClassVar[int]
    CONTA_PAGAR_ID_FIELD_NUMBER: _ClassVar[int]
    ASSINADO_EM_FIELD_NUMBER: _ClassVar[int]
    ASSINADO_IP_FIELD_NUMBER: _ClassVar[int]
    OBS_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    fields: _metadata_pb2.BasicFields
    folha_id: str
    competencia: str
    tipo: _comum_pb2.TipoFolha
    colaborador_id: str
    colaborador_nome: str
    matricula: str
    pessoa_id: str
    pessoa_cpf: str
    cargo_nome: str
    departamento_nome: str
    centro_custo_id: str
    centro_custo_nome: str
    salario_base: float
    lancamentos: _containers.RepeatedCompositeFieldContainer[Lancamento]
    total_proventos: float
    total_descontos: float
    liquido: float
    data_pagamento: _timestamp_pb2.Timestamp
    fechado: bool
    conta_pagar_id: str
    assinado_em: _timestamp_pb2.Timestamp
    assinado_ip: str
    obs: str
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., folha_id: _Optional[str] = ..., competencia: _Optional[str] = ..., tipo: _Optional[_Union[_comum_pb2.TipoFolha, str]] = ..., colaborador_id: _Optional[str] = ..., colaborador_nome: _Optional[str] = ..., matricula: _Optional[str] = ..., pessoa_id: _Optional[str] = ..., pessoa_cpf: _Optional[str] = ..., cargo_nome: _Optional[str] = ..., departamento_nome: _Optional[str] = ..., centro_custo_id: _Optional[str] = ..., centro_custo_nome: _Optional[str] = ..., salario_base: _Optional[float] = ..., lancamentos: _Optional[_Iterable[_Union[Lancamento, _Mapping]]] = ..., total_proventos: _Optional[float] = ..., total_descontos: _Optional[float] = ..., liquido: _Optional[float] = ..., data_pagamento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., fechado: _Optional[bool] = ..., conta_pagar_id: _Optional[str] = ..., assinado_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., assinado_ip: _Optional[str] = ..., obs: _Optional[str] = ...) -> None: ...

class Lancamento(_message.Message):
    __slots__ = ("id", "evento_id", "codigo", "nome", "tipo", "referencia", "valor", "origem", "origem_evento", "vale_id", "parcela")
    ID_FIELD_NUMBER: _ClassVar[int]
    EVENTO_ID_FIELD_NUMBER: _ClassVar[int]
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    REFERENCIA_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_EVENTO_FIELD_NUMBER: _ClassVar[int]
    VALE_ID_FIELD_NUMBER: _ClassVar[int]
    PARCELA_FIELD_NUMBER: _ClassVar[int]
    id: str
    evento_id: str
    codigo: str
    nome: str
    tipo: _eventofolha_pb2.TipoEvento
    referencia: str
    valor: float
    origem: OrigemLancamento
    origem_evento: _eventofolha_pb2.OrigemEvento
    vale_id: str
    parcela: int
    def __init__(self, id: _Optional[str] = ..., evento_id: _Optional[str] = ..., codigo: _Optional[str] = ..., nome: _Optional[str] = ..., tipo: _Optional[_Union[_eventofolha_pb2.TipoEvento, str]] = ..., referencia: _Optional[str] = ..., valor: _Optional[float] = ..., origem: _Optional[_Union[OrigemLancamento, str]] = ..., origem_evento: _Optional[_Union[_eventofolha_pb2.OrigemEvento, str]] = ..., vale_id: _Optional[str] = ..., parcela: _Optional[int] = ...) -> None: ...

class UpdateHoleriteRequest(_message.Message):
    __slots__ = ("id", "holerite", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    HOLERITE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    holerite: Holerite
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., holerite: _Optional[_Union[Holerite, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateHoleriteResponse(_message.Message):
    __slots__ = ("holerite",)
    HOLERITE_FIELD_NUMBER: _ClassVar[int]
    holerite: Holerite
    def __init__(self, holerite: _Optional[_Union[Holerite, _Mapping]] = ...) -> None: ...

class DeleteHoleriteRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteHoleriteResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetHoleriteRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetHoleriteResponse(_message.Message):
    __slots__ = ("holerite",)
    HOLERITE_FIELD_NUMBER: _ClassVar[int]
    holerite: Holerite
    def __init__(self, holerite: _Optional[_Union[Holerite, _Mapping]] = ...) -> None: ...

class ListHoleriteRequest(_message.Message):
    __slots__ = ("ids", "filter", "folha_id", "colaborador_id")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    FOLHA_ID_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    folha_id: str
    colaborador_id: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., folha_id: _Optional[str] = ..., colaborador_id: _Optional[str] = ...) -> None: ...

class ListHoleriteResponse(_message.Message):
    __slots__ = ("holerite_list",)
    HOLERITE_LIST_FIELD_NUMBER: _ClassVar[int]
    holerite_list: _containers.RepeatedCompositeFieldContainer[Holerite]
    def __init__(self, holerite_list: _Optional[_Iterable[_Union[Holerite, _Mapping]]] = ...) -> None: ...

class PrintHoleriteRequest(_message.Message):
    __slots__ = ("ids", "folha_id")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FOLHA_ID_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    folha_id: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., folha_id: _Optional[str] = ...) -> None: ...

class PrintHoleriteResponse(_message.Message):
    __slots__ = ("data",)
    DATA_FIELD_NUMBER: _ClassVar[int]
    data: str
    def __init__(self, data: _Optional[str] = ...) -> None: ...
