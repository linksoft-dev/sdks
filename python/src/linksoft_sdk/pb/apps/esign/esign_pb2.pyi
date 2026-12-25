import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from linksoft_sdk.pb.apps.filemanager import filemanager_pb2 as _filemanager_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class EnvelopeStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ENVELOPE_STATUS_UNSPECIFIED: _ClassVar[EnvelopeStatus]
    ENVELOPE_STATUS_PENDING: _ClassVar[EnvelopeStatus]
    ENVELOPE_STATUS_FINALIZING: _ClassVar[EnvelopeStatus]
    ENVELOPE_STATUS_COMPLETED: _ClassVar[EnvelopeStatus]
    ENVELOPE_STATUS_REJECTED: _ClassVar[EnvelopeStatus]
    ENVELOPE_STATUS_EXPIRED: _ClassVar[EnvelopeStatus]
    ENVELOPE_STATUS_CANCELED: _ClassVar[EnvelopeStatus]

class SignerStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SIGNER_STATUS_UNSPECIFIED: _ClassVar[SignerStatus]
    SIGNER_STATUS_PENDING: _ClassVar[SignerStatus]
    SIGNER_STATUS_VIEWED: _ClassVar[SignerStatus]
    SIGNER_STATUS_SIGNED: _ClassVar[SignerStatus]
    SIGNER_STATUS_REJECTED: _ClassVar[SignerStatus]

class SignerRole(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SIGNER_ROLE_UNSPECIFIED: _ClassVar[SignerRole]
    SIGNER_ROLE_PARTY: _ClassVar[SignerRole]
    SIGNER_ROLE_WITNESS: _ClassVar[SignerRole]
    SIGNER_ROLE_OTHER: _ClassVar[SignerRole]

class Channel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CHANNEL_UNSPECIFIED: _ClassVar[Channel]
    CHANNEL_EMAIL: _ClassVar[Channel]
    CHANNEL_WHATSAPP: _ClassVar[Channel]
    CHANNEL_BOTH: _ClassVar[Channel]

class OriginModule(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ORIGIN_MODULE_UNSPECIFIED: _ClassVar[OriginModule]
    ORIGIN_MODULE_CONTRACT: _ClassVar[OriginModule]
    ORIGIN_MODULE_SERVICE_ORDER: _ClassVar[OriginModule]
    ORIGIN_MODULE_ORDER: _ClassVar[OriginModule]
    ORIGIN_MODULE_QUOTE: _ClassVar[OriginModule]
    ORIGIN_MODULE_UPLOAD: _ClassVar[OriginModule]
    ORIGIN_MODULE_DAILY_REPORT: _ClassVar[OriginModule]
    ORIGIN_MODULE_RECEIPT: _ClassVar[OriginModule]
    ORIGIN_MODULE_LEGAL_DOCUMENT: _ClassVar[OriginModule]
    ORIGIN_MODULE_RESELLER_APPLICATION: _ClassVar[OriginModule]

class SignatureType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SIGNATURE_TYPE_UNSPECIFIED: _ClassVar[SignatureType]
    SIGNATURE_TYPE_DRAWN: _ClassVar[SignatureType]
    SIGNATURE_TYPE_TYPED: _ClassVar[SignatureType]

class SealStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SEAL_STATUS_NONE: _ClassVar[SealStatus]
    SEAL_STATUS_APPLIED: _ClassVar[SealStatus]
    SEAL_STATUS_FAILED: _ClassVar[SealStatus]
    SEAL_STATUS_SKIPPED: _ClassVar[SealStatus]

class EventType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EVENT_TYPE_UNSPECIFIED: _ClassVar[EventType]
    EVENT_TYPE_CREATED: _ClassVar[EventType]
    EVENT_TYPE_SENT: _ClassVar[EventType]
    EVENT_TYPE_SEND_FAILED: _ClassVar[EventType]
    EVENT_TYPE_VIEWED: _ClassVar[EventType]
    EVENT_TYPE_OTP_SENT: _ClassVar[EventType]
    EVENT_TYPE_OTP_VERIFIED: _ClassVar[EventType]
    EVENT_TYPE_SIGNED: _ClassVar[EventType]
    EVENT_TYPE_REJECTED: _ClassVar[EventType]
    EVENT_TYPE_REMINDER_SENT: _ClassVar[EventType]
    EVENT_TYPE_RESENT: _ClassVar[EventType]
    EVENT_TYPE_CANCELED: _ClassVar[EventType]
    EVENT_TYPE_EXPIRED: _ClassVar[EventType]
    EVENT_TYPE_FINALIZED: _ClassVar[EventType]
    EVENT_TYPE_SEAL_APPLIED: _ClassVar[EventType]
    EVENT_TYPE_SEAL_FAILED: _ClassVar[EventType]
    EVENT_TYPE_ATTACHED_TO_ORIGIN: _ClassVar[EventType]
    EVENT_TYPE_ATTACH_FAILED: _ClassVar[EventType]
    EVENT_TYPE_COPY_SENT: _ClassVar[EventType]
    EVENT_TYPE_FINALIZE_FAILED: _ClassVar[EventType]
ENVELOPE_STATUS_UNSPECIFIED: EnvelopeStatus
ENVELOPE_STATUS_PENDING: EnvelopeStatus
ENVELOPE_STATUS_FINALIZING: EnvelopeStatus
ENVELOPE_STATUS_COMPLETED: EnvelopeStatus
ENVELOPE_STATUS_REJECTED: EnvelopeStatus
ENVELOPE_STATUS_EXPIRED: EnvelopeStatus
ENVELOPE_STATUS_CANCELED: EnvelopeStatus
SIGNER_STATUS_UNSPECIFIED: SignerStatus
SIGNER_STATUS_PENDING: SignerStatus
SIGNER_STATUS_VIEWED: SignerStatus
SIGNER_STATUS_SIGNED: SignerStatus
SIGNER_STATUS_REJECTED: SignerStatus
SIGNER_ROLE_UNSPECIFIED: SignerRole
SIGNER_ROLE_PARTY: SignerRole
SIGNER_ROLE_WITNESS: SignerRole
SIGNER_ROLE_OTHER: SignerRole
CHANNEL_UNSPECIFIED: Channel
CHANNEL_EMAIL: Channel
CHANNEL_WHATSAPP: Channel
CHANNEL_BOTH: Channel
ORIGIN_MODULE_UNSPECIFIED: OriginModule
ORIGIN_MODULE_CONTRACT: OriginModule
ORIGIN_MODULE_SERVICE_ORDER: OriginModule
ORIGIN_MODULE_ORDER: OriginModule
ORIGIN_MODULE_QUOTE: OriginModule
ORIGIN_MODULE_UPLOAD: OriginModule
ORIGIN_MODULE_DAILY_REPORT: OriginModule
ORIGIN_MODULE_RECEIPT: OriginModule
ORIGIN_MODULE_LEGAL_DOCUMENT: OriginModule
ORIGIN_MODULE_RESELLER_APPLICATION: OriginModule
SIGNATURE_TYPE_UNSPECIFIED: SignatureType
SIGNATURE_TYPE_DRAWN: SignatureType
SIGNATURE_TYPE_TYPED: SignatureType
SEAL_STATUS_NONE: SealStatus
SEAL_STATUS_APPLIED: SealStatus
SEAL_STATUS_FAILED: SealStatus
SEAL_STATUS_SKIPPED: SealStatus
EVENT_TYPE_UNSPECIFIED: EventType
EVENT_TYPE_CREATED: EventType
EVENT_TYPE_SENT: EventType
EVENT_TYPE_SEND_FAILED: EventType
EVENT_TYPE_VIEWED: EventType
EVENT_TYPE_OTP_SENT: EventType
EVENT_TYPE_OTP_VERIFIED: EventType
EVENT_TYPE_SIGNED: EventType
EVENT_TYPE_REJECTED: EventType
EVENT_TYPE_REMINDER_SENT: EventType
EVENT_TYPE_RESENT: EventType
EVENT_TYPE_CANCELED: EventType
EVENT_TYPE_EXPIRED: EventType
EVENT_TYPE_FINALIZED: EventType
EVENT_TYPE_SEAL_APPLIED: EventType
EVENT_TYPE_SEAL_FAILED: EventType
EVENT_TYPE_ATTACHED_TO_ORIGIN: EventType
EVENT_TYPE_ATTACH_FAILED: EventType
EVENT_TYPE_COPY_SENT: EventType
EVENT_TYPE_FINALIZE_FAILED: EventType

class Envelope(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "fields", "title", "status", "origin", "original_document", "signed_document", "signers", "events", "expires_at", "reminder_interval_days", "last_reminder_at", "verification_code", "seal", "term_text", "term_text_hash", "message", "report_name", "reject_reason", "cancel_reason", "completed_at", "finalize_error")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    ORIGINAL_DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    SIGNED_DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    SIGNERS_FIELD_NUMBER: _ClassVar[int]
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    REMINDER_INTERVAL_DAYS_FIELD_NUMBER: _ClassVar[int]
    LAST_REMINDER_AT_FIELD_NUMBER: _ClassVar[int]
    VERIFICATION_CODE_FIELD_NUMBER: _ClassVar[int]
    SEAL_FIELD_NUMBER: _ClassVar[int]
    TERM_TEXT_FIELD_NUMBER: _ClassVar[int]
    TERM_TEXT_HASH_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    REPORT_NAME_FIELD_NUMBER: _ClassVar[int]
    REJECT_REASON_FIELD_NUMBER: _ClassVar[int]
    CANCEL_REASON_FIELD_NUMBER: _ClassVar[int]
    COMPLETED_AT_FIELD_NUMBER: _ClassVar[int]
    FINALIZE_ERROR_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    fields: _metadata_pb2.BasicFields
    title: str
    status: EnvelopeStatus
    origin: Origin
    original_document: DocumentRef
    signed_document: DocumentRef
    signers: _containers.RepeatedCompositeFieldContainer[Signer]
    events: _containers.RepeatedCompositeFieldContainer[EnvelopeEvent]
    expires_at: _timestamp_pb2.Timestamp
    reminder_interval_days: int
    last_reminder_at: _timestamp_pb2.Timestamp
    verification_code: str
    seal: Seal
    term_text: str
    term_text_hash: str
    message: str
    report_name: str
    reject_reason: str
    cancel_reason: str
    completed_at: _timestamp_pb2.Timestamp
    finalize_error: str
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., title: _Optional[str] = ..., status: _Optional[_Union[EnvelopeStatus, str]] = ..., origin: _Optional[_Union[Origin, _Mapping]] = ..., original_document: _Optional[_Union[DocumentRef, _Mapping]] = ..., signed_document: _Optional[_Union[DocumentRef, _Mapping]] = ..., signers: _Optional[_Iterable[_Union[Signer, _Mapping]]] = ..., events: _Optional[_Iterable[_Union[EnvelopeEvent, _Mapping]]] = ..., expires_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., reminder_interval_days: _Optional[int] = ..., last_reminder_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., verification_code: _Optional[str] = ..., seal: _Optional[_Union[Seal, _Mapping]] = ..., term_text: _Optional[str] = ..., term_text_hash: _Optional[str] = ..., message: _Optional[str] = ..., report_name: _Optional[str] = ..., reject_reason: _Optional[str] = ..., cancel_reason: _Optional[str] = ..., completed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., finalize_error: _Optional[str] = ...) -> None: ...

class Origin(_message.Message):
    __slots__ = ("module", "record_id", "number", "person_id", "person_name")
    MODULE_FIELD_NUMBER: _ClassVar[int]
    RECORD_ID_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_NAME_FIELD_NUMBER: _ClassVar[int]
    module: OriginModule
    record_id: str
    number: int
    person_id: str
    person_name: str
    def __init__(self, module: _Optional[_Union[OriginModule, str]] = ..., record_id: _Optional[str] = ..., number: _Optional[int] = ..., person_id: _Optional[str] = ..., person_name: _Optional[str] = ...) -> None: ...

class DocumentRef(_message.Message):
    __slots__ = ("file_id", "file_hash", "file_name", "sha256", "size", "link")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_HASH_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    SHA256_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    LINK_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    file_hash: str
    file_name: str
    sha256: str
    size: int
    link: str
    def __init__(self, file_id: _Optional[str] = ..., file_hash: _Optional[str] = ..., file_name: _Optional[str] = ..., sha256: _Optional[str] = ..., size: _Optional[int] = ..., link: _Optional[str] = ...) -> None: ...

class Signer(_message.Message):
    __slots__ = ("id", "name", "email", "phone", "cpf", "role", "channel", "status", "token_version", "otp", "evidence", "reject_reason", "last_sent_at", "send_count", "last_send_error")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    CPF_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    TOKEN_VERSION_FIELD_NUMBER: _ClassVar[int]
    OTP_FIELD_NUMBER: _ClassVar[int]
    EVIDENCE_FIELD_NUMBER: _ClassVar[int]
    REJECT_REASON_FIELD_NUMBER: _ClassVar[int]
    LAST_SENT_AT_FIELD_NUMBER: _ClassVar[int]
    SEND_COUNT_FIELD_NUMBER: _ClassVar[int]
    LAST_SEND_ERROR_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    email: str
    phone: str
    cpf: str
    role: SignerRole
    channel: Channel
    status: SignerStatus
    token_version: int
    otp: SignerOtp
    evidence: SignerEvidence
    reject_reason: str
    last_sent_at: _timestamp_pb2.Timestamp
    send_count: int
    last_send_error: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ..., phone: _Optional[str] = ..., cpf: _Optional[str] = ..., role: _Optional[_Union[SignerRole, str]] = ..., channel: _Optional[_Union[Channel, str]] = ..., status: _Optional[_Union[SignerStatus, str]] = ..., token_version: _Optional[int] = ..., otp: _Optional[_Union[SignerOtp, _Mapping]] = ..., evidence: _Optional[_Union[SignerEvidence, _Mapping]] = ..., reject_reason: _Optional[str] = ..., last_sent_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., send_count: _Optional[int] = ..., last_send_error: _Optional[str] = ...) -> None: ...

class SignerOtp(_message.Message):
    __slots__ = ("code_hash", "expires_at", "attempts", "sent_at", "sends_in_window", "window_started_at", "verified_at", "channel")
    CODE_HASH_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    ATTEMPTS_FIELD_NUMBER: _ClassVar[int]
    SENT_AT_FIELD_NUMBER: _ClassVar[int]
    SENDS_IN_WINDOW_FIELD_NUMBER: _ClassVar[int]
    WINDOW_STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    VERIFIED_AT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    code_hash: str
    expires_at: _timestamp_pb2.Timestamp
    attempts: int
    sent_at: _timestamp_pb2.Timestamp
    sends_in_window: int
    window_started_at: _timestamp_pb2.Timestamp
    verified_at: _timestamp_pb2.Timestamp
    channel: Channel
    def __init__(self, code_hash: _Optional[str] = ..., expires_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., attempts: _Optional[int] = ..., sent_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., sends_in_window: _Optional[int] = ..., window_started_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., verified_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., channel: _Optional[_Union[Channel, str]] = ...) -> None: ...

class SignerEvidence(_message.Message):
    __slots__ = ("ip", "user_agent", "viewed_at", "otp_verified_at", "otp_channel", "otp_destination_masked", "term_accepted_at", "term_hash", "signed_at", "signature_type", "typed_name", "signature_file_id", "signature_file_hash", "document_sha256", "geolocation")
    IP_FIELD_NUMBER: _ClassVar[int]
    USER_AGENT_FIELD_NUMBER: _ClassVar[int]
    VIEWED_AT_FIELD_NUMBER: _ClassVar[int]
    OTP_VERIFIED_AT_FIELD_NUMBER: _ClassVar[int]
    OTP_CHANNEL_FIELD_NUMBER: _ClassVar[int]
    OTP_DESTINATION_MASKED_FIELD_NUMBER: _ClassVar[int]
    TERM_ACCEPTED_AT_FIELD_NUMBER: _ClassVar[int]
    TERM_HASH_FIELD_NUMBER: _ClassVar[int]
    SIGNED_AT_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_TYPE_FIELD_NUMBER: _ClassVar[int]
    TYPED_NAME_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_FILE_HASH_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_SHA256_FIELD_NUMBER: _ClassVar[int]
    GEOLOCATION_FIELD_NUMBER: _ClassVar[int]
    ip: str
    user_agent: str
    viewed_at: _timestamp_pb2.Timestamp
    otp_verified_at: _timestamp_pb2.Timestamp
    otp_channel: Channel
    otp_destination_masked: str
    term_accepted_at: _timestamp_pb2.Timestamp
    term_hash: str
    signed_at: _timestamp_pb2.Timestamp
    signature_type: SignatureType
    typed_name: str
    signature_file_id: str
    signature_file_hash: str
    document_sha256: str
    geolocation: Geolocation
    def __init__(self, ip: _Optional[str] = ..., user_agent: _Optional[str] = ..., viewed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., otp_verified_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., otp_channel: _Optional[_Union[Channel, str]] = ..., otp_destination_masked: _Optional[str] = ..., term_accepted_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., term_hash: _Optional[str] = ..., signed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., signature_type: _Optional[_Union[SignatureType, str]] = ..., typed_name: _Optional[str] = ..., signature_file_id: _Optional[str] = ..., signature_file_hash: _Optional[str] = ..., document_sha256: _Optional[str] = ..., geolocation: _Optional[_Union[Geolocation, _Mapping]] = ...) -> None: ...

class Geolocation(_message.Message):
    __slots__ = ("lat", "lng", "accuracy")
    LAT_FIELD_NUMBER: _ClassVar[int]
    LNG_FIELD_NUMBER: _ClassVar[int]
    ACCURACY_FIELD_NUMBER: _ClassVar[int]
    lat: float
    lng: float
    accuracy: float
    def __init__(self, lat: _Optional[float] = ..., lng: _Optional[float] = ..., accuracy: _Optional[float] = ...) -> None: ...

class EnvelopeEvent(_message.Message):
    __slots__ = ("type", "at", "signer_id", "description", "ip")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    SIGNER_ID_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    IP_FIELD_NUMBER: _ClassVar[int]
    type: EventType
    at: _timestamp_pb2.Timestamp
    signer_id: str
    description: str
    ip: str
    def __init__(self, type: _Optional[_Union[EventType, str]] = ..., at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., signer_id: _Optional[str] = ..., description: _Optional[str] = ..., ip: _Optional[str] = ...) -> None: ...

class Seal(_message.Message):
    __slots__ = ("status", "applied_at", "certificate_subject", "error")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    APPLIED_AT_FIELD_NUMBER: _ClassVar[int]
    CERTIFICATE_SUBJECT_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    status: SealStatus
    applied_at: _timestamp_pb2.Timestamp
    certificate_subject: str
    error: str
    def __init__(self, status: _Optional[_Union[SealStatus, str]] = ..., applied_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., certificate_subject: _Optional[str] = ..., error: _Optional[str] = ...) -> None: ...

class GetEnvelopeRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetEnvelopeResponse(_message.Message):
    __slots__ = ("envelope",)
    ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    envelope: Envelope
    def __init__(self, envelope: _Optional[_Union[Envelope, _Mapping]] = ...) -> None: ...

class ListEnvelopeRequest(_message.Message):
    __slots__ = ("ids", "origin_record_id", "status", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_RECORD_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    origin_record_id: str
    status: EnvelopeStatus
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., origin_record_id: _Optional[str] = ..., status: _Optional[_Union[EnvelopeStatus, str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListEnvelopeResponse(_message.Message):
    __slots__ = ("envelope_list",)
    ENVELOPE_LIST_FIELD_NUMBER: _ClassVar[int]
    envelope_list: _containers.RepeatedCompositeFieldContainer[Envelope]
    def __init__(self, envelope_list: _Optional[_Iterable[_Union[Envelope, _Mapping]]] = ...) -> None: ...

class SendItem(_message.Message):
    __slots__ = ("module", "record_id", "signers", "upload", "title")
    MODULE_FIELD_NUMBER: _ClassVar[int]
    RECORD_ID_FIELD_NUMBER: _ClassVar[int]
    SIGNERS_FIELD_NUMBER: _ClassVar[int]
    UPLOAD_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    module: OriginModule
    record_id: str
    signers: _containers.RepeatedCompositeFieldContainer[Signer]
    upload: _filemanager_pb2.File
    title: str
    def __init__(self, module: _Optional[_Union[OriginModule, str]] = ..., record_id: _Optional[str] = ..., signers: _Optional[_Iterable[_Union[Signer, _Mapping]]] = ..., upload: _Optional[_Union[_filemanager_pb2.File, _Mapping]] = ..., title: _Optional[str] = ...) -> None: ...

class SendRequest(_message.Message):
    __slots__ = ("items", "extra_signers", "channel", "message", "expiration_days", "email_integration_id", "whatsapp_integration_id", "report_name")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    EXTRA_SIGNERS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    EXPIRATION_DAYS_FIELD_NUMBER: _ClassVar[int]
    EMAIL_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    REPORT_NAME_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[SendItem]
    extra_signers: _containers.RepeatedCompositeFieldContainer[Signer]
    channel: Channel
    message: str
    expiration_days: int
    email_integration_id: str
    whatsapp_integration_id: str
    report_name: str
    def __init__(self, items: _Optional[_Iterable[_Union[SendItem, _Mapping]]] = ..., extra_signers: _Optional[_Iterable[_Union[Signer, _Mapping]]] = ..., channel: _Optional[_Union[Channel, str]] = ..., message: _Optional[str] = ..., expiration_days: _Optional[int] = ..., email_integration_id: _Optional[str] = ..., whatsapp_integration_id: _Optional[str] = ..., report_name: _Optional[str] = ...) -> None: ...

class SendResult(_message.Message):
    __slots__ = ("record_id", "envelope", "error", "whatsapp_web_message")
    RECORD_ID_FIELD_NUMBER: _ClassVar[int]
    ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_WEB_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    record_id: str
    envelope: Envelope
    error: str
    whatsapp_web_message: str
    def __init__(self, record_id: _Optional[str] = ..., envelope: _Optional[_Union[Envelope, _Mapping]] = ..., error: _Optional[str] = ..., whatsapp_web_message: _Optional[str] = ...) -> None: ...

class SendResponse(_message.Message):
    __slots__ = ("results",)
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    results: _containers.RepeatedCompositeFieldContainer[SendResult]
    def __init__(self, results: _Optional[_Iterable[_Union[SendResult, _Mapping]]] = ...) -> None: ...

class CancelRequest(_message.Message):
    __slots__ = ("id", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CancelResponse(_message.Message):
    __slots__ = ("envelope",)
    ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    envelope: Envelope
    def __init__(self, envelope: _Optional[_Union[Envelope, _Mapping]] = ...) -> None: ...

class ResendRequest(_message.Message):
    __slots__ = ("id", "signer_id", "email", "phone", "channel")
    ID_FIELD_NUMBER: _ClassVar[int]
    SIGNER_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    id: str
    signer_id: str
    email: str
    phone: str
    channel: Channel
    def __init__(self, id: _Optional[str] = ..., signer_id: _Optional[str] = ..., email: _Optional[str] = ..., phone: _Optional[str] = ..., channel: _Optional[_Union[Channel, str]] = ...) -> None: ...

class ResendResponse(_message.Message):
    __slots__ = ("envelope", "whatsapp_web_message")
    ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    WHATSAPP_WEB_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    envelope: Envelope
    whatsapp_web_message: str
    def __init__(self, envelope: _Optional[_Union[Envelope, _Mapping]] = ..., whatsapp_web_message: _Optional[str] = ...) -> None: ...

class FinalizeRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class FinalizeResponse(_message.Message):
    __slots__ = ("envelope",)
    ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    envelope: Envelope
    def __init__(self, envelope: _Optional[_Union[Envelope, _Mapping]] = ...) -> None: ...

class DownloadRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class DownloadResponse(_message.Message):
    __slots__ = ("file_name", "link", "signed")
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    LINK_FIELD_NUMBER: _ClassVar[int]
    SIGNED_FIELD_NUMBER: _ClassVar[int]
    file_name: str
    link: str
    signed: bool
    def __init__(self, file_name: _Optional[str] = ..., link: _Optional[str] = ..., signed: _Optional[bool] = ...) -> None: ...

class GetPublicRequest(_message.Message):
    __slots__ = ("token",)
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    token: str
    def __init__(self, token: _Optional[str] = ...) -> None: ...

class PublicEnvelopeView(_message.Message):
    __slots__ = ("org_name", "org_document", "title", "signer_name", "email_masked", "phone_masked", "signer_status", "envelope_status", "expires_at", "term_text", "term_text_hash", "otp_verified", "can_email", "can_whatsapp", "message", "document_sha256", "verification_code", "signed_document_available", "signer_role", "document_file_name")
    ORG_NAME_FIELD_NUMBER: _ClassVar[int]
    ORG_DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SIGNER_NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_MASKED_FIELD_NUMBER: _ClassVar[int]
    PHONE_MASKED_FIELD_NUMBER: _ClassVar[int]
    SIGNER_STATUS_FIELD_NUMBER: _ClassVar[int]
    ENVELOPE_STATUS_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    TERM_TEXT_FIELD_NUMBER: _ClassVar[int]
    TERM_TEXT_HASH_FIELD_NUMBER: _ClassVar[int]
    OTP_VERIFIED_FIELD_NUMBER: _ClassVar[int]
    CAN_EMAIL_FIELD_NUMBER: _ClassVar[int]
    CAN_WHATSAPP_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_SHA256_FIELD_NUMBER: _ClassVar[int]
    VERIFICATION_CODE_FIELD_NUMBER: _ClassVar[int]
    SIGNED_DOCUMENT_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    SIGNER_ROLE_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    org_name: str
    org_document: str
    title: str
    signer_name: str
    email_masked: str
    phone_masked: str
    signer_status: SignerStatus
    envelope_status: EnvelopeStatus
    expires_at: _timestamp_pb2.Timestamp
    term_text: str
    term_text_hash: str
    otp_verified: bool
    can_email: bool
    can_whatsapp: bool
    message: str
    document_sha256: str
    verification_code: str
    signed_document_available: bool
    signer_role: str
    document_file_name: str
    def __init__(self, org_name: _Optional[str] = ..., org_document: _Optional[str] = ..., title: _Optional[str] = ..., signer_name: _Optional[str] = ..., email_masked: _Optional[str] = ..., phone_masked: _Optional[str] = ..., signer_status: _Optional[_Union[SignerStatus, str]] = ..., envelope_status: _Optional[_Union[EnvelopeStatus, str]] = ..., expires_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., term_text: _Optional[str] = ..., term_text_hash: _Optional[str] = ..., otp_verified: _Optional[bool] = ..., can_email: _Optional[bool] = ..., can_whatsapp: _Optional[bool] = ..., message: _Optional[str] = ..., document_sha256: _Optional[str] = ..., verification_code: _Optional[str] = ..., signed_document_available: _Optional[bool] = ..., signer_role: _Optional[str] = ..., document_file_name: _Optional[str] = ...) -> None: ...

class GetPublicResponse(_message.Message):
    __slots__ = ("view",)
    VIEW_FIELD_NUMBER: _ClassVar[int]
    view: PublicEnvelopeView
    def __init__(self, view: _Optional[_Union[PublicEnvelopeView, _Mapping]] = ...) -> None: ...

class GetPublicDocumentRequest(_message.Message):
    __slots__ = ("token",)
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    token: str
    def __init__(self, token: _Optional[str] = ...) -> None: ...

class GetPublicDocumentResponse(_message.Message):
    __slots__ = ("file_name", "pdf_base64")
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    PDF_BASE64_FIELD_NUMBER: _ClassVar[int]
    file_name: str
    pdf_base64: str
    def __init__(self, file_name: _Optional[str] = ..., pdf_base64: _Optional[str] = ...) -> None: ...

class SendOtpRequest(_message.Message):
    __slots__ = ("token", "channel")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    token: str
    channel: Channel
    def __init__(self, token: _Optional[str] = ..., channel: _Optional[_Union[Channel, str]] = ...) -> None: ...

class SendOtpResponse(_message.Message):
    __slots__ = ("expires_at", "destination_masked", "resend_after_seconds")
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_MASKED_FIELD_NUMBER: _ClassVar[int]
    RESEND_AFTER_SECONDS_FIELD_NUMBER: _ClassVar[int]
    expires_at: _timestamp_pb2.Timestamp
    destination_masked: str
    resend_after_seconds: int
    def __init__(self, expires_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., destination_masked: _Optional[str] = ..., resend_after_seconds: _Optional[int] = ...) -> None: ...

class VerifyOtpRequest(_message.Message):
    __slots__ = ("token", "code")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    token: str
    code: str
    def __init__(self, token: _Optional[str] = ..., code: _Optional[str] = ...) -> None: ...

class VerifyOtpResponse(_message.Message):
    __slots__ = ("verified",)
    VERIFIED_FIELD_NUMBER: _ClassVar[int]
    verified: bool
    def __init__(self, verified: _Optional[bool] = ...) -> None: ...

class SignRequest(_message.Message):
    __slots__ = ("token", "term_accepted", "term_text_hash", "signature_type", "signature_png_base64", "typed_name", "geolocation")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    TERM_ACCEPTED_FIELD_NUMBER: _ClassVar[int]
    TERM_TEXT_HASH_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_TYPE_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_PNG_BASE64_FIELD_NUMBER: _ClassVar[int]
    TYPED_NAME_FIELD_NUMBER: _ClassVar[int]
    GEOLOCATION_FIELD_NUMBER: _ClassVar[int]
    token: str
    term_accepted: bool
    term_text_hash: str
    signature_type: SignatureType
    signature_png_base64: str
    typed_name: str
    geolocation: Geolocation
    def __init__(self, token: _Optional[str] = ..., term_accepted: _Optional[bool] = ..., term_text_hash: _Optional[str] = ..., signature_type: _Optional[_Union[SignatureType, str]] = ..., signature_png_base64: _Optional[str] = ..., typed_name: _Optional[str] = ..., geolocation: _Optional[_Union[Geolocation, _Mapping]] = ...) -> None: ...

class SignResponse(_message.Message):
    __slots__ = ("signer_status", "envelope_status")
    SIGNER_STATUS_FIELD_NUMBER: _ClassVar[int]
    ENVELOPE_STATUS_FIELD_NUMBER: _ClassVar[int]
    signer_status: SignerStatus
    envelope_status: EnvelopeStatus
    def __init__(self, signer_status: _Optional[_Union[SignerStatus, str]] = ..., envelope_status: _Optional[_Union[EnvelopeStatus, str]] = ...) -> None: ...

class RejectRequest(_message.Message):
    __slots__ = ("token", "reason")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    token: str
    reason: str
    def __init__(self, token: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class RejectResponse(_message.Message):
    __slots__ = ("envelope_status",)
    ENVELOPE_STATUS_FIELD_NUMBER: _ClassVar[int]
    envelope_status: EnvelopeStatus
    def __init__(self, envelope_status: _Optional[_Union[EnvelopeStatus, str]] = ...) -> None: ...

class VerifyRequest(_message.Message):
    __slots__ = ("code",)
    CODE_FIELD_NUMBER: _ClassVar[int]
    code: str
    def __init__(self, code: _Optional[str] = ...) -> None: ...

class VerifySigner(_message.Message):
    __slots__ = ("name", "role", "signed_at", "email_masked", "ip_masked", "signature_type")
    NAME_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    SIGNED_AT_FIELD_NUMBER: _ClassVar[int]
    EMAIL_MASKED_FIELD_NUMBER: _ClassVar[int]
    IP_MASKED_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_TYPE_FIELD_NUMBER: _ClassVar[int]
    name: str
    role: SignerRole
    signed_at: _timestamp_pb2.Timestamp
    email_masked: str
    ip_masked: str
    signature_type: SignatureType
    def __init__(self, name: _Optional[str] = ..., role: _Optional[_Union[SignerRole, str]] = ..., signed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., email_masked: _Optional[str] = ..., ip_masked: _Optional[str] = ..., signature_type: _Optional[_Union[SignatureType, str]] = ...) -> None: ...

class VerifyResponse(_message.Message):
    __slots__ = ("valid", "org_name", "title", "status", "completed_at", "original_sha256", "signed_sha256", "signers", "seal")
    VALID_FIELD_NUMBER: _ClassVar[int]
    ORG_NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    COMPLETED_AT_FIELD_NUMBER: _ClassVar[int]
    ORIGINAL_SHA256_FIELD_NUMBER: _ClassVar[int]
    SIGNED_SHA256_FIELD_NUMBER: _ClassVar[int]
    SIGNERS_FIELD_NUMBER: _ClassVar[int]
    SEAL_FIELD_NUMBER: _ClassVar[int]
    valid: bool
    org_name: str
    title: str
    status: EnvelopeStatus
    completed_at: _timestamp_pb2.Timestamp
    original_sha256: str
    signed_sha256: str
    signers: _containers.RepeatedCompositeFieldContainer[VerifySigner]
    seal: Seal
    def __init__(self, valid: _Optional[bool] = ..., org_name: _Optional[str] = ..., title: _Optional[str] = ..., status: _Optional[_Union[EnvelopeStatus, str]] = ..., completed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., original_sha256: _Optional[str] = ..., signed_sha256: _Optional[str] = ..., signers: _Optional[_Iterable[_Union[VerifySigner, _Mapping]]] = ..., seal: _Optional[_Union[Seal, _Mapping]] = ...) -> None: ...
