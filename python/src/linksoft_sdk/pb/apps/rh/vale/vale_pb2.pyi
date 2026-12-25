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

class TipoVale(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIPO_VALE_UNSPECIFIED: _ClassVar[TipoVale]
    TIPO_VALE_VALE: _ClassVar[TipoVale]
    TIPO_VALE_EMPRESTIMO: _ClassVar[TipoVale]
    TIPO_VALE_COMPRA: _ClassVar[TipoVale]

class SituacaoVale(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_VALE_UNSPECIFIED: _ClassVar[SituacaoVale]
    SITUACAO_VALE_ABERTO: _ClassVar[SituacaoVale]
    SITUACAO_VALE_QUITADO: _ClassVar[SituacaoVale]
TIPO_VALE_UNSPECIFIED: TipoVale
TIPO_VALE_VALE: TipoVale
TIPO_VALE_EMPRESTIMO: TipoVale
TIPO_VALE_COMPRA: TipoVale
SITUACAO_VALE_UNSPECIFIED: SituacaoVale
SITUACAO_VALE_ABERTO: SituacaoVale
SITUACAO_VALE_QUITADO: SituacaoVale

class Vale(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "colaborador_id", "colaborador_nome", "tipo", "data", "valor", "parcelas", "competencia_inicial", "descricao", "lanca_conta_pagar", "conta_pagar_id", "situacao", "parcelas_lista", "valor_descontado", "saldo")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_ID_FIELD_NUMBER: _ClassVar[int]
    COLABORADOR_NOME_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    PARCELAS_FIELD_NUMBER: _ClassVar[int]
    COMPETENCIA_INICIAL_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    LANCA_CONTA_PAGAR_FIELD_NUMBER: _ClassVar[int]
    CONTA_PAGAR_ID_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    PARCELAS_LISTA_FIELD_NUMBER: _ClassVar[int]
    VALOR_DESCONTADO_FIELD_NUMBER: _ClassVar[int]
    SALDO_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    fields: _metadata_pb2.BasicFields
    colaborador_id: str
    colaborador_nome: str
    tipo: TipoVale
    data: _timestamp_pb2.Timestamp
    valor: float
    parcelas: int
    competencia_inicial: str
    descricao: str
    lanca_conta_pagar: bool
    conta_pagar_id: str
    situacao: SituacaoVale
    parcelas_lista: _containers.RepeatedCompositeFieldContainer[ParcelaVale]
    valor_descontado: float
    saldo: float
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., colaborador_id: _Optional[str] = ..., colaborador_nome: _Optional[str] = ..., tipo: _Optional[_Union[TipoVale, str]] = ..., data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., valor: _Optional[float] = ..., parcelas: _Optional[int] = ..., competencia_inicial: _Optional[str] = ..., descricao: _Optional[str] = ..., lanca_conta_pagar: _Optional[bool] = ..., conta_pagar_id: _Optional[str] = ..., situacao: _Optional[_Union[SituacaoVale, str]] = ..., parcelas_lista: _Optional[_Iterable[_Union[ParcelaVale, _Mapping]]] = ..., valor_descontado: _Optional[float] = ..., saldo: _Optional[float] = ...) -> None: ...

class ParcelaVale(_message.Message):
    __slots__ = ("numero", "competencia", "valor", "descontada", "folha_id")
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    DESCONTADA_FIELD_NUMBER: _ClassVar[int]
    FOLHA_ID_FIELD_NUMBER: _ClassVar[int]
    numero: int
    competencia: str
    valor: float
    descontada: bool
    folha_id: str
    def __init__(self, numero: _Optional[int] = ..., competencia: _Optional[str] = ..., valor: _Optional[float] = ..., descontada: _Optional[bool] = ..., folha_id: _Optional[str] = ...) -> None: ...

class CreateValeRequest(_message.Message):
    __slots__ = ("vale",)
    VALE_FIELD_NUMBER: _ClassVar[int]
    vale: Vale
    def __init__(self, vale: _Optional[_Union[Vale, _Mapping]] = ...) -> None: ...

class CreateValeResponse(_message.Message):
    __slots__ = ("vale",)
    VALE_FIELD_NUMBER: _ClassVar[int]
    vale: Vale
    def __init__(self, vale: _Optional[_Union[Vale, _Mapping]] = ...) -> None: ...

class UpdateValeRequest(_message.Message):
    __slots__ = ("id", "vale", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    VALE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    vale: Vale
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., vale: _Optional[_Union[Vale, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateValeResponse(_message.Message):
    __slots__ = ("vale",)
    VALE_FIELD_NUMBER: _ClassVar[int]
    vale: Vale
    def __init__(self, vale: _Optional[_Union[Vale, _Mapping]] = ...) -> None: ...

class DeleteValeRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteValeResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetValeRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetValeResponse(_message.Message):
    __slots__ = ("vale",)
    VALE_FIELD_NUMBER: _ClassVar[int]
    vale: Vale
    def __init__(self, vale: _Optional[_Union[Vale, _Mapping]] = ...) -> None: ...

class ListValeRequest(_message.Message):
    __slots__ = ("ids", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListValeResponse(_message.Message):
    __slots__ = ("vale_list",)
    VALE_LIST_FIELD_NUMBER: _ClassVar[int]
    vale_list: _containers.RepeatedCompositeFieldContainer[Vale]
    def __init__(self, vale_list: _Optional[_Iterable[_Union[Vale, _Mapping]]] = ...) -> None: ...
