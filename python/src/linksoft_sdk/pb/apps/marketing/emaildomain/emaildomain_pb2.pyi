import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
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

class EmailDomainStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EMAIL_DOMAIN_STATUS_UNSPECIFIED: _ClassVar[EmailDomainStatus]
    EMAIL_DOMAIN_STATUS_PENDING: _ClassVar[EmailDomainStatus]
    EMAIL_DOMAIN_STATUS_VERIFIED: _ClassVar[EmailDomainStatus]
    EMAIL_DOMAIN_STATUS_FAILED: _ClassVar[EmailDomainStatus]

class DnsRecordPurpose(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DNS_RECORD_PURPOSE_UNSPECIFIED: _ClassVar[DnsRecordPurpose]
    DNS_RECORD_PURPOSE_DKIM: _ClassVar[DnsRecordPurpose]
    DNS_RECORD_PURPOSE_MAIL_FROM: _ClassVar[DnsRecordPurpose]
    DNS_RECORD_PURPOSE_DMARC: _ClassVar[DnsRecordPurpose]

class DnsRecordStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DNS_RECORD_STATUS_UNSPECIFIED: _ClassVar[DnsRecordStatus]
    DNS_RECORD_STATUS_PENDING: _ClassVar[DnsRecordStatus]
    DNS_RECORD_STATUS_VERIFIED: _ClassVar[DnsRecordStatus]
    DNS_RECORD_STATUS_FAILED: _ClassVar[DnsRecordStatus]
EMAIL_DOMAIN_STATUS_UNSPECIFIED: EmailDomainStatus
EMAIL_DOMAIN_STATUS_PENDING: EmailDomainStatus
EMAIL_DOMAIN_STATUS_VERIFIED: EmailDomainStatus
EMAIL_DOMAIN_STATUS_FAILED: EmailDomainStatus
DNS_RECORD_PURPOSE_UNSPECIFIED: DnsRecordPurpose
DNS_RECORD_PURPOSE_DKIM: DnsRecordPurpose
DNS_RECORD_PURPOSE_MAIL_FROM: DnsRecordPurpose
DNS_RECORD_PURPOSE_DMARC: DnsRecordPurpose
DNS_RECORD_STATUS_UNSPECIFIED: DnsRecordStatus
DNS_RECORD_STATUS_PENDING: DnsRecordStatus
DNS_RECORD_STATUS_VERIFIED: DnsRecordStatus
DNS_RECORD_STATUS_FAILED: DnsRecordStatus

class DnsRecord(_message.Message):
    __slots__ = ("purpose", "type", "name", "value", "status")
    PURPOSE_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    purpose: DnsRecordPurpose
    type: str
    name: str
    value: str
    status: DnsRecordStatus
    def __init__(self, purpose: _Optional[_Union[DnsRecordPurpose, str]] = ..., type: _Optional[str] = ..., name: _Optional[str] = ..., value: _Optional[str] = ..., status: _Optional[_Union[DnsRecordStatus, str]] = ...) -> None: ...

class EmailDomain(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "fields", "domain", "status", "dns_records", "verified_at", "last_checked_at")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    DOMAIN_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    DNS_RECORDS_FIELD_NUMBER: _ClassVar[int]
    VERIFIED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_CHECKED_AT_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    fields: _metadata_pb2.BasicFields
    domain: str
    status: EmailDomainStatus
    dns_records: _containers.RepeatedCompositeFieldContainer[DnsRecord]
    verified_at: _timestamp_pb2.Timestamp
    last_checked_at: _timestamp_pb2.Timestamp
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., domain: _Optional[str] = ..., status: _Optional[_Union[EmailDomainStatus, str]] = ..., dns_records: _Optional[_Iterable[_Union[DnsRecord, _Mapping]]] = ..., verified_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_checked_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CreateEmailDomainRequest(_message.Message):
    __slots__ = ("email_domain",)
    EMAIL_DOMAIN_FIELD_NUMBER: _ClassVar[int]
    email_domain: EmailDomain
    def __init__(self, email_domain: _Optional[_Union[EmailDomain, _Mapping]] = ...) -> None: ...

class CreateEmailDomainResponse(_message.Message):
    __slots__ = ("email_domain",)
    EMAIL_DOMAIN_FIELD_NUMBER: _ClassVar[int]
    email_domain: EmailDomain
    def __init__(self, email_domain: _Optional[_Union[EmailDomain, _Mapping]] = ...) -> None: ...

class DeleteEmailDomainRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteEmailDomainResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetEmailDomainRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetEmailDomainResponse(_message.Message):
    __slots__ = ("email_domain",)
    EMAIL_DOMAIN_FIELD_NUMBER: _ClassVar[int]
    email_domain: EmailDomain
    def __init__(self, email_domain: _Optional[_Union[EmailDomain, _Mapping]] = ...) -> None: ...

class ListEmailDomainRequest(_message.Message):
    __slots__ = ("ids", "domain", "status", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    DOMAIN_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    domain: str
    status: EmailDomainStatus
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., domain: _Optional[str] = ..., status: _Optional[_Union[EmailDomainStatus, str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListEmailDomainResponse(_message.Message):
    __slots__ = ("email_domain_list",)
    EMAIL_DOMAIN_LIST_FIELD_NUMBER: _ClassVar[int]
    email_domain_list: _containers.RepeatedCompositeFieldContainer[EmailDomain]
    def __init__(self, email_domain_list: _Optional[_Iterable[_Union[EmailDomain, _Mapping]]] = ...) -> None: ...

class VerifyEmailDomainRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class VerifyEmailDomainResponse(_message.Message):
    __slots__ = ("status", "message")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    status: EmailDomainStatus
    message: str
    def __init__(self, status: _Optional[_Union[EmailDomainStatus, str]] = ..., message: _Optional[str] = ...) -> None: ...
