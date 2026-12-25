import datetime

from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    STATUS_UNSPECIFIED: _ClassVar[Status]
    STATUS_ACTIVE: _ClassVar[Status]
    STATUS_INACTIVE: _ClassVar[Status]

class CashbackStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CASHBACK_STATUS_UNSPECIFIED: _ClassVar[CashbackStatus]
    CASHBACK_STATUS_CREDITED: _ClassVar[CashbackStatus]
    CASHBACK_STATUS_PENDING: _ClassVar[CashbackStatus]
    CASHBACK_STATUS_USED: _ClassVar[CashbackStatus]
    CASHBACK_STATUS_EXPIRED: _ClassVar[CashbackStatus]
    CASHBACK_STATUS_CANCELLED: _ClassVar[CashbackStatus]

class CashbackMovementType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CASHBACK_MOVEMENT_TYPE_UNSPECIFIED: _ClassVar[CashbackMovementType]
    CASHBACK_MOVEMENT_TYPE_OUTGOING: _ClassVar[CashbackMovementType]
    CASHBACK_MOVEMENT_TYPE_INCOMING: _ClassVar[CashbackMovementType]
STATUS_UNSPECIFIED: Status
STATUS_ACTIVE: Status
STATUS_INACTIVE: Status
CASHBACK_STATUS_UNSPECIFIED: CashbackStatus
CASHBACK_STATUS_CREDITED: CashbackStatus
CASHBACK_STATUS_PENDING: CashbackStatus
CASHBACK_STATUS_USED: CashbackStatus
CASHBACK_STATUS_EXPIRED: CashbackStatus
CASHBACK_STATUS_CANCELLED: CashbackStatus
CASHBACK_MOVEMENT_TYPE_UNSPECIFIED: CashbackMovementType
CASHBACK_MOVEMENT_TYPE_OUTGOING: CashbackMovementType
CASHBACK_MOVEMENT_TYPE_INCOMING: CashbackMovementType

class Cashback(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "status", "person_id", "name", "name2", "cpf_cnpj", "ident", "notes", "cashback_value", "cashback_pending")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    NAME2_FIELD_NUMBER: _ClassVar[int]
    CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    IDENT_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    CASHBACK_VALUE_FIELD_NUMBER: _ClassVar[int]
    CASHBACK_PENDING_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    status: Status
    person_id: str
    name: str
    name2: str
    cpf_cnpj: str
    ident: str
    notes: str
    cashback_value: float
    cashback_pending: float
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., status: _Optional[_Union[Status, str]] = ..., person_id: _Optional[str] = ..., name: _Optional[str] = ..., name2: _Optional[str] = ..., cpf_cnpj: _Optional[str] = ..., ident: _Optional[str] = ..., notes: _Optional[str] = ..., cashback_value: _Optional[float] = ..., cashback_pending: _Optional[float] = ...) -> None: ...

class CreateRequest(_message.Message):
    __slots__ = ("cashback",)
    CASHBACK_FIELD_NUMBER: _ClassVar[int]
    cashback: Cashback
    def __init__(self, cashback: _Optional[_Union[Cashback, _Mapping]] = ...) -> None: ...

class CreateResponse(_message.Message):
    __slots__ = ("cashback",)
    CASHBACK_FIELD_NUMBER: _ClassVar[int]
    cashback: Cashback
    def __init__(self, cashback: _Optional[_Union[Cashback, _Mapping]] = ...) -> None: ...

class UpdateRequest(_message.Message):
    __slots__ = ("id", "cashback", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    CASHBACK_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    cashback: Cashback
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., cashback: _Optional[_Union[Cashback, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateResponse(_message.Message):
    __slots__ = ("cashback",)
    CASHBACK_FIELD_NUMBER: _ClassVar[int]
    cashback: Cashback
    def __init__(self, cashback: _Optional[_Union[Cashback, _Mapping]] = ...) -> None: ...

class DeleteRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetResponse(_message.Message):
    __slots__ = ("cashback",)
    CASHBACK_FIELD_NUMBER: _ClassVar[int]
    cashback: Cashback
    def __init__(self, cashback: _Optional[_Union[Cashback, _Mapping]] = ...) -> None: ...

class ListRequest(_message.Message):
    __slots__ = ("ids", "page_size", "page_token", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    page_size: int
    page_token: str
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListResponse(_message.Message):
    __slots__ = ("cashback_list", "next_page_token")
    CASHBACK_LIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    cashback_list: _containers.RepeatedCompositeFieldContainer[Cashback]
    next_page_token: str
    def __init__(self, cashback_list: _Optional[_Iterable[_Union[Cashback, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class UsageRecord(_message.Message):
    __slots__ = ("origin_id", "value", "description")
    ORIGIN_ID_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    origin_id: str
    value: float
    description: str
    def __init__(self, origin_id: _Optional[str] = ..., value: _Optional[float] = ..., description: _Optional[str] = ...) -> None: ...

class CashbackTransaction(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "person_id", "type", "status", "credit_date", "expiration_date", "origin", "origin_number", "origin_id", "description", "value", "value_used", "usage_records", "linked_movement_ids")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CREDIT_DATE_FIELD_NUMBER: _ClassVar[int]
    EXPIRATION_DATE_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_ID_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    VALUE_USED_FIELD_NUMBER: _ClassVar[int]
    USAGE_RECORDS_FIELD_NUMBER: _ClassVar[int]
    LINKED_MOVEMENT_IDS_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    person_id: str
    type: CashbackMovementType
    status: CashbackStatus
    credit_date: _timestamp_pb2.Timestamp
    expiration_date: _timestamp_pb2.Timestamp
    origin: str
    origin_number: int
    origin_id: str
    description: str
    value: float
    value_used: float
    usage_records: _containers.RepeatedCompositeFieldContainer[UsageRecord]
    linked_movement_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., person_id: _Optional[str] = ..., type: _Optional[_Union[CashbackMovementType, str]] = ..., status: _Optional[_Union[CashbackStatus, str]] = ..., credit_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., expiration_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., origin: _Optional[str] = ..., origin_number: _Optional[int] = ..., origin_id: _Optional[str] = ..., description: _Optional[str] = ..., value: _Optional[float] = ..., value_used: _Optional[float] = ..., usage_records: _Optional[_Iterable[_Union[UsageRecord, _Mapping]]] = ..., linked_movement_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class RegisterCashbackRequest(_message.Message):
    __slots__ = ("cashback_transaction",)
    CASHBACK_TRANSACTION_FIELD_NUMBER: _ClassVar[int]
    cashback_transaction: CashbackTransaction
    def __init__(self, cashback_transaction: _Optional[_Union[CashbackTransaction, _Mapping]] = ...) -> None: ...

class RegisterCashbackResponse(_message.Message):
    __slots__ = ("cashback",)
    CASHBACK_FIELD_NUMBER: _ClassVar[int]
    cashback: Cashback
    def __init__(self, cashback: _Optional[_Union[Cashback, _Mapping]] = ...) -> None: ...

class CancelCashbackRequest(_message.Message):
    __slots__ = ("cashback_transaction",)
    CASHBACK_TRANSACTION_FIELD_NUMBER: _ClassVar[int]
    cashback_transaction: CashbackTransaction
    def __init__(self, cashback_transaction: _Optional[_Union[CashbackTransaction, _Mapping]] = ...) -> None: ...

class CancelCashbackResponse(_message.Message):
    __slots__ = ("cashback",)
    CASHBACK_FIELD_NUMBER: _ClassVar[int]
    cashback: Cashback
    def __init__(self, cashback: _Optional[_Union[Cashback, _Mapping]] = ...) -> None: ...

class RegisterUsageRequest(_message.Message):
    __slots__ = ("cashback_transaction",)
    CASHBACK_TRANSACTION_FIELD_NUMBER: _ClassVar[int]
    cashback_transaction: CashbackTransaction
    def __init__(self, cashback_transaction: _Optional[_Union[CashbackTransaction, _Mapping]] = ...) -> None: ...

class RegisterUsageResponse(_message.Message):
    __slots__ = ("cashback",)
    CASHBACK_FIELD_NUMBER: _ClassVar[int]
    cashback: Cashback
    def __init__(self, cashback: _Optional[_Union[Cashback, _Mapping]] = ...) -> None: ...

class CreditExpireRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CreditExpireResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
