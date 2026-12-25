import datetime

from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.api import resource_pb2 as _resource_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class BillingStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BILLING_STATUS_UNSPECIFIED: _ClassVar[BillingStatus]
    BILLING_STATUS_SENT: _ClassVar[BillingStatus]
    BILLING_STATUS_DELIVERED: _ClassVar[BillingStatus]
    BILLING_STATUS_READ: _ClassVar[BillingStatus]
    BILLING_STATUS_FAILED: _ClassVar[BillingStatus]
    BILLING_STATUS_CANCELLED: _ClassVar[BillingStatus]
    BILLING_STATUS_PAYMENT_CLAIMED: _ClassVar[BillingStatus]
    BILLING_STATUS_PENDING: _ClassVar[BillingStatus]

class BillingChannel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BILLING_CHANNEL_UNSPECIFIED: _ClassVar[BillingChannel]
    BILLING_CHANNEL_EMAIL: _ClassVar[BillingChannel]
    BILLING_CHANNEL_WHATSAPP: _ClassVar[BillingChannel]
    BILLING_CHANNEL_SMS: _ClassVar[BillingChannel]

class BillingTrigger(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BILLING_TRIGGER_UNSPECIFIED: _ClassVar[BillingTrigger]
    BILLING_TRIGGER_MANUAL: _ClassVar[BillingTrigger]
    BILLING_TRIGGER_AUTOMATIC: _ClassVar[BillingTrigger]

class BillingOriginType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BILLING_ORIGIN_TYPE_UNSPECIFIED: _ClassVar[BillingOriginType]
    BILLING_ORIGIN_TYPE_PEDIDO: _ClassVar[BillingOriginType]
    BILLING_ORIGIN_TYPE_ORCAMENTO: _ClassVar[BillingOriginType]
    BILLING_ORIGIN_TYPE_OS: _ClassVar[BillingOriginType]
    BILLING_ORIGIN_TYPE_CONTRACT: _ClassVar[BillingOriginType]
    BILLING_ORIGIN_TYPE_CONTRACTSALES: _ClassVar[BillingOriginType]
    BILLING_ORIGIN_TYPE_AUTHORIZATION: _ClassVar[BillingOriginType]
    BILLING_ORIGIN_TYPE_CART: _ClassVar[BillingOriginType]
    BILLING_ORIGIN_TYPE_RENT_CAR: _ClassVar[BillingOriginType]
    BILLING_ORIGIN_TYPE_CONTA_RECEBER: _ClassVar[BillingOriginType]
BILLING_STATUS_UNSPECIFIED: BillingStatus
BILLING_STATUS_SENT: BillingStatus
BILLING_STATUS_DELIVERED: BillingStatus
BILLING_STATUS_READ: BillingStatus
BILLING_STATUS_FAILED: BillingStatus
BILLING_STATUS_CANCELLED: BillingStatus
BILLING_STATUS_PAYMENT_CLAIMED: BillingStatus
BILLING_STATUS_PENDING: BillingStatus
BILLING_CHANNEL_UNSPECIFIED: BillingChannel
BILLING_CHANNEL_EMAIL: BillingChannel
BILLING_CHANNEL_WHATSAPP: BillingChannel
BILLING_CHANNEL_SMS: BillingChannel
BILLING_TRIGGER_UNSPECIFIED: BillingTrigger
BILLING_TRIGGER_MANUAL: BillingTrigger
BILLING_TRIGGER_AUTOMATIC: BillingTrigger
BILLING_ORIGIN_TYPE_UNSPECIFIED: BillingOriginType
BILLING_ORIGIN_TYPE_PEDIDO: BillingOriginType
BILLING_ORIGIN_TYPE_ORCAMENTO: BillingOriginType
BILLING_ORIGIN_TYPE_OS: BillingOriginType
BILLING_ORIGIN_TYPE_CONTRACT: BillingOriginType
BILLING_ORIGIN_TYPE_CONTRACTSALES: BillingOriginType
BILLING_ORIGIN_TYPE_AUTHORIZATION: BillingOriginType
BILLING_ORIGIN_TYPE_CART: BillingOriginType
BILLING_ORIGIN_TYPE_RENT_CAR: BillingOriginType
BILLING_ORIGIN_TYPE_CONTA_RECEBER: BillingOriginType

class Billing(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "number", "status", "channel", "value", "message_id", "origin_type", "origin_id", "origin_number", "origin_description", "contact", "history", "payment_claim", "trigger", "billing_plan_id", "billing_plan_name", "due_date", "integration_id", "integration_name", "sent_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_TYPE_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_ID_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    CONTACT_FIELD_NUMBER: _ClassVar[int]
    HISTORY_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_CLAIM_FIELD_NUMBER: _ClassVar[int]
    TRIGGER_FIELD_NUMBER: _ClassVar[int]
    BILLING_PLAN_ID_FIELD_NUMBER: _ClassVar[int]
    BILLING_PLAN_NAME_FIELD_NUMBER: _ClassVar[int]
    DUE_DATE_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_NAME_FIELD_NUMBER: _ClassVar[int]
    SENT_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    number: int
    status: BillingStatus
    channel: BillingChannel
    value: float
    message_id: str
    origin_type: BillingOriginType
    origin_id: str
    origin_number: str
    origin_description: str
    contact: Contact
    history: _containers.RepeatedCompositeFieldContainer[BillingHistory]
    payment_claim: PaymentClaim
    trigger: BillingTrigger
    billing_plan_id: str
    billing_plan_name: str
    due_date: _timestamp_pb2.Timestamp
    integration_id: str
    integration_name: str
    sent_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., number: _Optional[int] = ..., status: _Optional[_Union[BillingStatus, str]] = ..., channel: _Optional[_Union[BillingChannel, str]] = ..., value: _Optional[float] = ..., message_id: _Optional[str] = ..., origin_type: _Optional[_Union[BillingOriginType, str]] = ..., origin_id: _Optional[str] = ..., origin_number: _Optional[str] = ..., origin_description: _Optional[str] = ..., contact: _Optional[_Union[Contact, _Mapping]] = ..., history: _Optional[_Iterable[_Union[BillingHistory, _Mapping]]] = ..., payment_claim: _Optional[_Union[PaymentClaim, _Mapping]] = ..., trigger: _Optional[_Union[BillingTrigger, str]] = ..., billing_plan_id: _Optional[str] = ..., billing_plan_name: _Optional[str] = ..., due_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., integration_id: _Optional[str] = ..., integration_name: _Optional[str] = ..., sent_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class BillingHistory(_message.Message):
    __slots__ = ("id", "user_id", "user_name", "status", "date_time", "description")
    ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    DATE_TIME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    id: str
    user_id: str
    user_name: str
    status: BillingStatus
    date_time: _timestamp_pb2.Timestamp
    description: str
    def __init__(self, id: _Optional[str] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., status: _Optional[_Union[BillingStatus, str]] = ..., date_time: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., description: _Optional[str] = ...) -> None: ...

class Contact(_message.Message):
    __slots__ = ("id", "name", "document_number", "email", "phone")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_NUMBER_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    document_number: str
    email: str
    phone: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., document_number: _Optional[str] = ..., email: _Optional[str] = ..., phone: _Optional[str] = ...) -> None: ...

class PaymentClaim(_message.Message):
    __slots__ = ("claimed_at", "ip", "user_agent")
    CLAIMED_AT_FIELD_NUMBER: _ClassVar[int]
    IP_FIELD_NUMBER: _ClassVar[int]
    USER_AGENT_FIELD_NUMBER: _ClassVar[int]
    claimed_at: _timestamp_pb2.Timestamp
    ip: str
    user_agent: str
    def __init__(self, claimed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., ip: _Optional[str] = ..., user_agent: _Optional[str] = ...) -> None: ...

class CreateRequest(_message.Message):
    __slots__ = ("billing",)
    BILLING_FIELD_NUMBER: _ClassVar[int]
    billing: Billing
    def __init__(self, billing: _Optional[_Union[Billing, _Mapping]] = ...) -> None: ...

class CreateResponse(_message.Message):
    __slots__ = ("billing",)
    BILLING_FIELD_NUMBER: _ClassVar[int]
    billing: Billing
    def __init__(self, billing: _Optional[_Union[Billing, _Mapping]] = ...) -> None: ...

class UpdateRequest(_message.Message):
    __slots__ = ("id", "billing", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    BILLING_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    billing: Billing
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., billing: _Optional[_Union[Billing, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateResponse(_message.Message):
    __slots__ = ("billing",)
    BILLING_FIELD_NUMBER: _ClassVar[int]
    billing: Billing
    def __init__(self, billing: _Optional[_Union[Billing, _Mapping]] = ...) -> None: ...

class DeleteRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetResponse(_message.Message):
    __slots__ = ("billing",)
    BILLING_FIELD_NUMBER: _ClassVar[int]
    billing: Billing
    def __init__(self, billing: _Optional[_Union[Billing, _Mapping]] = ...) -> None: ...

class ListRequest(_message.Message):
    __slots__ = ("ids", "status", "channel", "origin_type", "origin_id", "origin_number", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_TYPE_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_ID_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_NUMBER_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    status: BillingStatus
    channel: BillingChannel
    origin_type: BillingOriginType
    origin_id: str
    origin_number: str
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., status: _Optional[_Union[BillingStatus, str]] = ..., channel: _Optional[_Union[BillingChannel, str]] = ..., origin_type: _Optional[_Union[BillingOriginType, str]] = ..., origin_id: _Optional[str] = ..., origin_number: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListResponse(_message.Message):
    __slots__ = ("billing_list",)
    BILLING_LIST_FIELD_NUMBER: _ClassVar[int]
    billing_list: _containers.RepeatedCompositeFieldContainer[Billing]
    def __init__(self, billing_list: _Optional[_Iterable[_Union[Billing, _Mapping]]] = ...) -> None: ...

class DashboardRequest(_message.Message):
    __slots__ = ("to", "billing_plan_id")
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    BILLING_PLAN_ID_FIELD_NUMBER: _ClassVar[int]
    to: _timestamp_pb2.Timestamp
    billing_plan_id: str
    def __init__(self, to: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., billing_plan_id: _Optional[str] = ..., **kwargs) -> None: ...

class DashboardTotals(_message.Message):
    __slots__ = ("envios", "documentos", "clientes", "valor_cobrado", "falhas", "lidas", "alegou_pagamento", "automaticas", "manuais", "media_envios_documento")
    ENVIOS_FIELD_NUMBER: _ClassVar[int]
    DOCUMENTOS_FIELD_NUMBER: _ClassVar[int]
    CLIENTES_FIELD_NUMBER: _ClassVar[int]
    VALOR_COBRADO_FIELD_NUMBER: _ClassVar[int]
    FALHAS_FIELD_NUMBER: _ClassVar[int]
    LIDAS_FIELD_NUMBER: _ClassVar[int]
    ALEGOU_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    AUTOMATICAS_FIELD_NUMBER: _ClassVar[int]
    MANUAIS_FIELD_NUMBER: _ClassVar[int]
    MEDIA_ENVIOS_DOCUMENTO_FIELD_NUMBER: _ClassVar[int]
    envios: int
    documentos: int
    clientes: int
    valor_cobrado: float
    falhas: int
    lidas: int
    alegou_pagamento: int
    automaticas: int
    manuais: int
    media_envios_documento: float
    def __init__(self, envios: _Optional[int] = ..., documentos: _Optional[int] = ..., clientes: _Optional[int] = ..., valor_cobrado: _Optional[float] = ..., falhas: _Optional[int] = ..., lidas: _Optional[int] = ..., alegou_pagamento: _Optional[int] = ..., automaticas: _Optional[int] = ..., manuais: _Optional[int] = ..., media_envios_documento: _Optional[float] = ...) -> None: ...

class DashboardGroup(_message.Message):
    __slots__ = ("key", "label", "envios", "documentos", "valor", "falhas", "lidas")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    ENVIOS_FIELD_NUMBER: _ClassVar[int]
    DOCUMENTOS_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    FALHAS_FIELD_NUMBER: _ClassVar[int]
    LIDAS_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    envios: int
    documentos: int
    valor: float
    falhas: int
    lidas: int
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., envios: _Optional[int] = ..., documentos: _Optional[int] = ..., valor: _Optional[float] = ..., falhas: _Optional[int] = ..., lidas: _Optional[int] = ...) -> None: ...

class DashboardDay(_message.Message):
    __slots__ = ("day", "envios", "falhas", "valor")
    DAY_FIELD_NUMBER: _ClassVar[int]
    ENVIOS_FIELD_NUMBER: _ClassVar[int]
    FALHAS_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    day: str
    envios: int
    falhas: int
    valor: float
    def __init__(self, day: _Optional[str] = ..., envios: _Optional[int] = ..., falhas: _Optional[int] = ..., valor: _Optional[float] = ...) -> None: ...

class DashboardResponse(_message.Message):
    __slots__ = ("totals", "canais", "status", "planos", "documentos", "clientes", "dias")
    TOTALS_FIELD_NUMBER: _ClassVar[int]
    CANAIS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PLANOS_FIELD_NUMBER: _ClassVar[int]
    DOCUMENTOS_FIELD_NUMBER: _ClassVar[int]
    CLIENTES_FIELD_NUMBER: _ClassVar[int]
    DIAS_FIELD_NUMBER: _ClassVar[int]
    totals: DashboardTotals
    canais: _containers.RepeatedCompositeFieldContainer[DashboardGroup]
    status: _containers.RepeatedCompositeFieldContainer[DashboardGroup]
    planos: _containers.RepeatedCompositeFieldContainer[DashboardGroup]
    documentos: _containers.RepeatedCompositeFieldContainer[DashboardGroup]
    clientes: _containers.RepeatedCompositeFieldContainer[DashboardGroup]
    dias: _containers.RepeatedCompositeFieldContainer[DashboardDay]
    def __init__(self, totals: _Optional[_Union[DashboardTotals, _Mapping]] = ..., canais: _Optional[_Iterable[_Union[DashboardGroup, _Mapping]]] = ..., status: _Optional[_Iterable[_Union[DashboardGroup, _Mapping]]] = ..., planos: _Optional[_Iterable[_Union[DashboardGroup, _Mapping]]] = ..., documentos: _Optional[_Iterable[_Union[DashboardGroup, _Mapping]]] = ..., clientes: _Optional[_Iterable[_Union[DashboardGroup, _Mapping]]] = ..., dias: _Optional[_Iterable[_Union[DashboardDay, _Mapping]]] = ...) -> None: ...
