import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import struct_pb2 as _struct_pb2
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

class DecisionChannel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DECISION_CHANNEL_UNSPECIFIED: _ClassVar[DecisionChannel]
    DECISION_CHANNEL_ACCESS_CODE: _ClassVar[DecisionChannel]
    DECISION_CHANNEL_PASSWORD: _ClassVar[DecisionChannel]
    DECISION_CHANNEL_QUEUE: _ClassVar[DecisionChannel]

class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    STATUS_UNSPECIFIED: _ClassVar[Status]
    STATUS_PENDING: _ClassVar[Status]
    STATUS_APPROVED: _ClassVar[Status]
    STATUS_REJECTED: _ClassVar[Status]
    STATUS_EXPIRED: _ClassVar[Status]
DECISION_CHANNEL_UNSPECIFIED: DecisionChannel
DECISION_CHANNEL_ACCESS_CODE: DecisionChannel
DECISION_CHANNEL_PASSWORD: DecisionChannel
DECISION_CHANNEL_QUEUE: DecisionChannel
STATUS_UNSPECIFIED: Status
STATUS_PENDING: Status
STATUS_APPROVED: Status
STATUS_REJECTED: Status
STATUS_EXPIRED: Status

class Approval(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "fields", "number", "type", "type_name", "status", "record_id", "record_label", "summary", "scope", "reason", "record_route", "record_fields", "record_table", "approver_id", "approver_name", "decided_at", "decision_note", "decision_channel", "expires_at")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    TYPE_NAME_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    RECORD_ID_FIELD_NUMBER: _ClassVar[int]
    RECORD_LABEL_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    RECORD_ROUTE_FIELD_NUMBER: _ClassVar[int]
    RECORD_FIELDS_FIELD_NUMBER: _ClassVar[int]
    RECORD_TABLE_FIELD_NUMBER: _ClassVar[int]
    APPROVER_ID_FIELD_NUMBER: _ClassVar[int]
    APPROVER_NAME_FIELD_NUMBER: _ClassVar[int]
    DECIDED_AT_FIELD_NUMBER: _ClassVar[int]
    DECISION_NOTE_FIELD_NUMBER: _ClassVar[int]
    DECISION_CHANNEL_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    fields: _metadata_pb2.BasicFields
    number: int
    type: str
    type_name: str
    status: Status
    record_id: str
    record_label: str
    summary: str
    scope: _struct_pb2.Struct
    reason: str
    record_route: str
    record_fields: _containers.RepeatedCompositeFieldContainer[ApprovalField]
    record_table: ApprovalTable
    approver_id: str
    approver_name: str
    decided_at: _timestamp_pb2.Timestamp
    decision_note: str
    decision_channel: DecisionChannel
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., number: _Optional[int] = ..., type: _Optional[str] = ..., type_name: _Optional[str] = ..., status: _Optional[_Union[Status, str]] = ..., record_id: _Optional[str] = ..., record_label: _Optional[str] = ..., summary: _Optional[str] = ..., scope: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., reason: _Optional[str] = ..., record_route: _Optional[str] = ..., record_fields: _Optional[_Iterable[_Union[ApprovalField, _Mapping]]] = ..., record_table: _Optional[_Union[ApprovalTable, _Mapping]] = ..., approver_id: _Optional[str] = ..., approver_name: _Optional[str] = ..., decided_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., decision_note: _Optional[str] = ..., decision_channel: _Optional[_Union[DecisionChannel, str]] = ..., expires_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ApprovalField(_message.Message):
    __slots__ = ("label", "value")
    LABEL_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    label: str
    value: str
    def __init__(self, label: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...

class ApprovalTableColumn(_message.Message):
    __slots__ = ("label", "numeric")
    LABEL_FIELD_NUMBER: _ClassVar[int]
    NUMERIC_FIELD_NUMBER: _ClassVar[int]
    label: str
    numeric: bool
    def __init__(self, label: _Optional[str] = ..., numeric: _Optional[bool] = ...) -> None: ...

class ApprovalTableRow(_message.Message):
    __slots__ = ("cells",)
    CELLS_FIELD_NUMBER: _ClassVar[int]
    cells: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, cells: _Optional[_Iterable[str]] = ...) -> None: ...

class ApprovalTable(_message.Message):
    __slots__ = ("columns", "rows")
    COLUMNS_FIELD_NUMBER: _ClassVar[int]
    ROWS_FIELD_NUMBER: _ClassVar[int]
    columns: _containers.RepeatedCompositeFieldContainer[ApprovalTableColumn]
    rows: _containers.RepeatedCompositeFieldContainer[ApprovalTableRow]
    def __init__(self, columns: _Optional[_Iterable[_Union[ApprovalTableColumn, _Mapping]]] = ..., rows: _Optional[_Iterable[_Union[ApprovalTableRow, _Mapping]]] = ...) -> None: ...

class GetApprovalRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetApprovalResponse(_message.Message):
    __slots__ = ("approval",)
    APPROVAL_FIELD_NUMBER: _ClassVar[int]
    approval: Approval
    def __init__(self, approval: _Optional[_Union[Approval, _Mapping]] = ...) -> None: ...

class ListApprovalRequest(_message.Message):
    __slots__ = ("ids", "type", "status", "record_id", "only_mine_to_approve", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    RECORD_ID_FIELD_NUMBER: _ClassVar[int]
    ONLY_MINE_TO_APPROVE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    type: str
    status: Status
    record_id: str
    only_mine_to_approve: bool
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., type: _Optional[str] = ..., status: _Optional[_Union[Status, str]] = ..., record_id: _Optional[str] = ..., only_mine_to_approve: _Optional[bool] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListApprovalResponse(_message.Message):
    __slots__ = ("approval_list",)
    APPROVAL_LIST_FIELD_NUMBER: _ClassVar[int]
    approval_list: _containers.RepeatedCompositeFieldContainer[Approval]
    def __init__(self, approval_list: _Optional[_Iterable[_Union[Approval, _Mapping]]] = ...) -> None: ...

class RequestApprovalRequest(_message.Message):
    __slots__ = ("type", "record_id", "record_label", "summary", "scope", "reason", "access_code", "login", "password")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    RECORD_ID_FIELD_NUMBER: _ClassVar[int]
    RECORD_LABEL_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    ACCESS_CODE_FIELD_NUMBER: _ClassVar[int]
    LOGIN_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    type: str
    record_id: str
    record_label: str
    summary: str
    scope: _struct_pb2.Struct
    reason: str
    access_code: str
    login: str
    password: str
    def __init__(self, type: _Optional[str] = ..., record_id: _Optional[str] = ..., record_label: _Optional[str] = ..., summary: _Optional[str] = ..., scope: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., reason: _Optional[str] = ..., access_code: _Optional[str] = ..., login: _Optional[str] = ..., password: _Optional[str] = ...) -> None: ...

class RequestApprovalResponse(_message.Message):
    __slots__ = ("approval",)
    APPROVAL_FIELD_NUMBER: _ClassVar[int]
    approval: Approval
    def __init__(self, approval: _Optional[_Union[Approval, _Mapping]] = ...) -> None: ...

class DecideRequest(_message.Message):
    __slots__ = ("id", "approve", "note")
    ID_FIELD_NUMBER: _ClassVar[int]
    APPROVE_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    id: str
    approve: bool
    note: str
    def __init__(self, id: _Optional[str] = ..., approve: _Optional[bool] = ..., note: _Optional[str] = ...) -> None: ...

class DecideResponse(_message.Message):
    __slots__ = ("approval",)
    APPROVAL_FIELD_NUMBER: _ClassVar[int]
    approval: Approval
    def __init__(self, approval: _Optional[_Union[Approval, _Mapping]] = ...) -> None: ...
