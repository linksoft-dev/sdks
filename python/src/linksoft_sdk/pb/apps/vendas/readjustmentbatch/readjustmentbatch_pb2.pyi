import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.apps.vendas.readjustmentplan import readjustmentplan_pb2 as _readjustmentplan_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Situacao(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_UNSPECIFIED: _ClassVar[Situacao]
    SITUACAO_PENDENTE: _ClassVar[Situacao]
    SITUACAO_APROVADO: _ClassVar[Situacao]
    SITUACAO_CANCELADO: _ClassVar[Situacao]
SITUACAO_UNSPECIFIED: Situacao
SITUACAO_PENDENTE: Situacao
SITUACAO_APROVADO: Situacao
SITUACAO_CANCELADO: Situacao

class ItemLote(_message.Message):
    __slots__ = ("contrato", "pedido_id", "data", "valor_atual", "valor_novo", "descricao")
    CONTRATO_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    VALOR_ATUAL_FIELD_NUMBER: _ClassVar[int]
    VALOR_NOVO_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    contrato: _readjustmentplan_pb2.ContratoRef
    pedido_id: str
    data: _timestamp_pb2.Timestamp
    valor_atual: float
    valor_novo: float
    descricao: str
    def __init__(self, contrato: _Optional[_Union[_readjustmentplan_pb2.ContratoRef, _Mapping]] = ..., pedido_id: _Optional[str] = ..., data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., valor_atual: _Optional[float] = ..., valor_novo: _Optional[float] = ..., descricao: _Optional[str] = ...) -> None: ...

class ReadjustmentBatch(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "fields", "plan_id", "plan_name", "situacao", "itens", "total_atual", "total_novo", "approved_by", "approved_at")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    PLAN_ID_FIELD_NUMBER: _ClassVar[int]
    PLAN_NAME_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    ITENS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_ATUAL_FIELD_NUMBER: _ClassVar[int]
    TOTAL_NOVO_FIELD_NUMBER: _ClassVar[int]
    APPROVED_BY_FIELD_NUMBER: _ClassVar[int]
    APPROVED_AT_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    fields: _metadata_pb2.BasicFields
    plan_id: str
    plan_name: str
    situacao: Situacao
    itens: _containers.RepeatedCompositeFieldContainer[ItemLote]
    total_atual: float
    total_novo: float
    approved_by: str
    approved_at: _timestamp_pb2.Timestamp
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., plan_id: _Optional[str] = ..., plan_name: _Optional[str] = ..., situacao: _Optional[_Union[Situacao, str]] = ..., itens: _Optional[_Iterable[_Union[ItemLote, _Mapping]]] = ..., total_atual: _Optional[float] = ..., total_novo: _Optional[float] = ..., approved_by: _Optional[str] = ..., approved_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CreateReadjustmentBatchRequest(_message.Message):
    __slots__ = ("readjustment_batch",)
    READJUSTMENT_BATCH_FIELD_NUMBER: _ClassVar[int]
    readjustment_batch: ReadjustmentBatch
    def __init__(self, readjustment_batch: _Optional[_Union[ReadjustmentBatch, _Mapping]] = ...) -> None: ...

class CreateReadjustmentBatchResponse(_message.Message):
    __slots__ = ("readjustment_batch",)
    READJUSTMENT_BATCH_FIELD_NUMBER: _ClassVar[int]
    readjustment_batch: ReadjustmentBatch
    def __init__(self, readjustment_batch: _Optional[_Union[ReadjustmentBatch, _Mapping]] = ...) -> None: ...

class UpdateReadjustmentBatchRequest(_message.Message):
    __slots__ = ("id", "readjustment_batch", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    READJUSTMENT_BATCH_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    readjustment_batch: ReadjustmentBatch
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., readjustment_batch: _Optional[_Union[ReadjustmentBatch, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateReadjustmentBatchResponse(_message.Message):
    __slots__ = ("readjustment_batch",)
    READJUSTMENT_BATCH_FIELD_NUMBER: _ClassVar[int]
    readjustment_batch: ReadjustmentBatch
    def __init__(self, readjustment_batch: _Optional[_Union[ReadjustmentBatch, _Mapping]] = ...) -> None: ...

class DeleteReadjustmentBatchRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteReadjustmentBatchResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetReadjustmentBatchRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetReadjustmentBatchResponse(_message.Message):
    __slots__ = ("readjustment_batch",)
    READJUSTMENT_BATCH_FIELD_NUMBER: _ClassVar[int]
    readjustment_batch: ReadjustmentBatch
    def __init__(self, readjustment_batch: _Optional[_Union[ReadjustmentBatch, _Mapping]] = ...) -> None: ...

class ListReadjustmentBatchRequest(_message.Message):
    __slots__ = ("ids", "name", "readjustment_batch", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    READJUSTMENT_BATCH_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    name: str
    readjustment_batch: ReadjustmentBatch
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., name: _Optional[str] = ..., readjustment_batch: _Optional[_Union[ReadjustmentBatch, _Mapping]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListReadjustmentBatchResponse(_message.Message):
    __slots__ = ("readjustment_batch_list",)
    READJUSTMENT_BATCH_LIST_FIELD_NUMBER: _ClassVar[int]
    readjustment_batch_list: _containers.RepeatedCompositeFieldContainer[ReadjustmentBatch]
    def __init__(self, readjustment_batch_list: _Optional[_Iterable[_Union[ReadjustmentBatch, _Mapping]]] = ...) -> None: ...

class ApproveReadjustmentBatchRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ApproveReadjustmentBatchResponse(_message.Message):
    __slots__ = ("situacao",)
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    situacao: Situacao
    def __init__(self, situacao: _Optional[_Union[Situacao, str]] = ...) -> None: ...

class CancelReadjustmentBatchRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class CancelReadjustmentBatchResponse(_message.Message):
    __slots__ = ("situacao",)
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    situacao: Situacao
    def __init__(self, situacao: _Optional[_Union[Situacao, str]] = ...) -> None: ...
