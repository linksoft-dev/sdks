import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.protobuf import struct_pb2 as _struct_pb2
from linksoft_sdk.pb.apps.vendas.pedido import pedido_pb2 as _pedido_pb2
from linksoft_sdk.pb.apps.vendas.readjustmentplan import readjustmentplan_pb2 as _readjustmentplan_pb2
from linksoft_sdk.pb.apps.vendas.readjustmentbatch import readjustmentbatch_pb2 as _readjustmentbatch_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ContractDashboardRequest(_message.Message):
    __slots__ = ("startDate", "endDate", "receivableStart", "receivableEnd", "refresh", "receivable_items")
    STARTDATE_FIELD_NUMBER: _ClassVar[int]
    ENDDATE_FIELD_NUMBER: _ClassVar[int]
    RECEIVABLESTART_FIELD_NUMBER: _ClassVar[int]
    RECEIVABLEEND_FIELD_NUMBER: _ClassVar[int]
    REFRESH_FIELD_NUMBER: _ClassVar[int]
    RECEIVABLE_ITEMS_FIELD_NUMBER: _ClassVar[int]
    startDate: str
    endDate: str
    receivableStart: str
    receivableEnd: str
    refresh: bool
    receivable_items: bool
    def __init__(self, startDate: _Optional[str] = ..., endDate: _Optional[str] = ..., receivableStart: _Optional[str] = ..., receivableEnd: _Optional[str] = ..., refresh: _Optional[bool] = ..., receivable_items: _Optional[bool] = ...) -> None: ...

class SimulateReadjustmentRequest(_message.Message):
    __slots__ = ("plan", "notice_channel")
    PLAN_FIELD_NUMBER: _ClassVar[int]
    NOTICE_CHANNEL_FIELD_NUMBER: _ClassVar[int]
    plan: _readjustmentplan_pb2.ReadjustmentPlan
    notice_channel: _readjustmentplan_pb2.Canal
    def __init__(self, plan: _Optional[_Union[_readjustmentplan_pb2.ReadjustmentPlan, _Mapping]] = ..., notice_channel: _Optional[_Union[_readjustmentplan_pb2.Canal, str]] = ...) -> None: ...

class ReadjustmentNoticePreview(_message.Message):
    __slots__ = ("contrato", "subject", "content")
    CONTRATO_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    contrato: _readjustmentplan_pb2.ContratoRef
    subject: str
    content: str
    def __init__(self, contrato: _Optional[_Union[_readjustmentplan_pb2.ContratoRef, _Mapping]] = ..., subject: _Optional[str] = ..., content: _Optional[str] = ...) -> None: ...

class ReadjustmentPreview(_message.Message):
    __slots__ = ("contrato", "pedido_id", "tags", "meses_sem_reajuste", "valor_atual", "valor_novo", "data")
    CONTRATO_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    MESES_SEM_REAJUSTE_FIELD_NUMBER: _ClassVar[int]
    VALOR_ATUAL_FIELD_NUMBER: _ClassVar[int]
    VALOR_NOVO_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    contrato: _readjustmentplan_pb2.ContratoRef
    pedido_id: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    meses_sem_reajuste: int
    valor_atual: float
    valor_novo: float
    data: _timestamp_pb2.Timestamp
    def __init__(self, contrato: _Optional[_Union[_readjustmentplan_pb2.ContratoRef, _Mapping]] = ..., pedido_id: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ..., meses_sem_reajuste: _Optional[int] = ..., valor_atual: _Optional[float] = ..., valor_novo: _Optional[float] = ..., data: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class SimulateReadjustmentResponse(_message.Message):
    __slots__ = ("quantidade", "total_atual", "total_novo", "percentual_medio", "indice_percentual", "contratos", "notice")
    QUANTIDADE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_ATUAL_FIELD_NUMBER: _ClassVar[int]
    TOTAL_NOVO_FIELD_NUMBER: _ClassVar[int]
    PERCENTUAL_MEDIO_FIELD_NUMBER: _ClassVar[int]
    INDICE_PERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    CONTRATOS_FIELD_NUMBER: _ClassVar[int]
    NOTICE_FIELD_NUMBER: _ClassVar[int]
    quantidade: int
    total_atual: float
    total_novo: float
    percentual_medio: float
    indice_percentual: float
    contratos: _containers.RepeatedCompositeFieldContainer[ReadjustmentPreview]
    notice: ReadjustmentNoticePreview
    def __init__(self, quantidade: _Optional[int] = ..., total_atual: _Optional[float] = ..., total_novo: _Optional[float] = ..., percentual_medio: _Optional[float] = ..., indice_percentual: _Optional[float] = ..., contratos: _Optional[_Iterable[_Union[ReadjustmentPreview, _Mapping]]] = ..., notice: _Optional[_Union[ReadjustmentNoticePreview, _Mapping]] = ...) -> None: ...

class GenerateReadjustmentBatchRequest(_message.Message):
    __slots__ = ("plan_id",)
    PLAN_ID_FIELD_NUMBER: _ClassVar[int]
    plan_id: str
    def __init__(self, plan_id: _Optional[str] = ...) -> None: ...

class GenerateReadjustmentBatchResponse(_message.Message):
    __slots__ = ("batch",)
    BATCH_FIELD_NUMBER: _ClassVar[int]
    batch: _readjustmentbatch_pb2.ReadjustmentBatch
    def __init__(self, batch: _Optional[_Union[_readjustmentbatch_pb2.ReadjustmentBatch, _Mapping]] = ...) -> None: ...
