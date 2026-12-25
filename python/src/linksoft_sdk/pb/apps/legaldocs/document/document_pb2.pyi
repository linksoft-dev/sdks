import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from linksoft_sdk.pb.apps.legaldocs import legaldocs_pb2 as _legaldocs_pb2
from linksoft_sdk.pb.apps.report import report_pb2 as _report_pb2
from linksoft_sdk.pb.apps.filemanager import filemanager_pb2 as _filemanager_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DocumentStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DOCUMENT_STATUS_UNSPECIFIED: _ClassVar[DocumentStatus]
    DOCUMENT_STATUS_DRAFT: _ClassVar[DocumentStatus]
    DOCUMENT_STATUS_SIGNED: _ClassVar[DocumentStatus]
    DOCUMENT_STATUS_CANCELED: _ClassVar[DocumentStatus]
DOCUMENT_STATUS_UNSPECIFIED: DocumentStatus
DOCUMENT_STATUS_DRAFT: DocumentStatus
DOCUMENT_STATUS_SIGNED: DocumentStatus
DOCUMENT_STATUS_CANCELED: DocumentStatus

class DocumentSource(_message.Message):
    __slots__ = ("type", "record_id", "label")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    RECORD_ID_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    type: str
    record_id: str
    label: str
    def __init__(self, type: _Optional[str] = ..., record_id: _Optional[str] = ..., label: _Optional[str] = ...) -> None: ...

class Signature(_message.Message):
    __slots__ = ("envelope_id", "signed_at", "verification_code", "verification_link", "file_id", "file_link", "signers")
    ENVELOPE_ID_FIELD_NUMBER: _ClassVar[int]
    SIGNED_AT_FIELD_NUMBER: _ClassVar[int]
    VERIFICATION_CODE_FIELD_NUMBER: _ClassVar[int]
    VERIFICATION_LINK_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_LINK_FIELD_NUMBER: _ClassVar[int]
    SIGNERS_FIELD_NUMBER: _ClassVar[int]
    envelope_id: str
    signed_at: _timestamp_pb2.Timestamp
    verification_code: str
    verification_link: str
    file_id: str
    file_link: str
    signers: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, envelope_id: _Optional[str] = ..., signed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., verification_code: _Optional[str] = ..., verification_link: _Optional[str] = ..., file_id: _Optional[str] = ..., file_link: _Optional[str] = ..., signers: _Optional[_Iterable[str]] = ...) -> None: ...

class LegalDocument(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "number", "title", "template_id", "template_name", "source", "parties", "value", "start_date", "end_date", "alert_days", "status", "signature", "files", "cancel_reason", "html")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_NAME_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    PARTIES_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    START_DATE_FIELD_NUMBER: _ClassVar[int]
    END_DATE_FIELD_NUMBER: _ClassVar[int]
    ALERT_DAYS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    CANCEL_REASON_FIELD_NUMBER: _ClassVar[int]
    HTML_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    fields: _metadata_pb2.BasicFields
    number: int
    title: str
    template_id: str
    template_name: str
    source: DocumentSource
    parties: _containers.RepeatedCompositeFieldContainer[_legaldocs_pb2.Party]
    value: float
    start_date: _timestamp_pb2.Timestamp
    end_date: _timestamp_pb2.Timestamp
    alert_days: int
    status: DocumentStatus
    signature: Signature
    files: _containers.RepeatedCompositeFieldContainer[_filemanager_pb2.File]
    cancel_reason: str
    html: str
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., number: _Optional[int] = ..., title: _Optional[str] = ..., template_id: _Optional[str] = ..., template_name: _Optional[str] = ..., source: _Optional[_Union[DocumentSource, _Mapping]] = ..., parties: _Optional[_Iterable[_Union[_legaldocs_pb2.Party, _Mapping]]] = ..., value: _Optional[float] = ..., start_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., end_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., alert_days: _Optional[int] = ..., status: _Optional[_Union[DocumentStatus, str]] = ..., signature: _Optional[_Union[Signature, _Mapping]] = ..., files: _Optional[_Iterable[_Union[_filemanager_pb2.File, _Mapping]]] = ..., cancel_reason: _Optional[str] = ..., html: _Optional[str] = ...) -> None: ...

class CreateLegalDocumentRequest(_message.Message):
    __slots__ = ("legal_document",)
    LEGAL_DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    legal_document: LegalDocument
    def __init__(self, legal_document: _Optional[_Union[LegalDocument, _Mapping]] = ...) -> None: ...

class CreateLegalDocumentResponse(_message.Message):
    __slots__ = ("legal_document",)
    LEGAL_DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    legal_document: LegalDocument
    def __init__(self, legal_document: _Optional[_Union[LegalDocument, _Mapping]] = ...) -> None: ...

class UpdateLegalDocumentRequest(_message.Message):
    __slots__ = ("id", "legal_document", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGAL_DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    legal_document: LegalDocument
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., legal_document: _Optional[_Union[LegalDocument, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateLegalDocumentResponse(_message.Message):
    __slots__ = ("legal_document",)
    LEGAL_DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    legal_document: LegalDocument
    def __init__(self, legal_document: _Optional[_Union[LegalDocument, _Mapping]] = ...) -> None: ...

class DeleteLegalDocumentRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteLegalDocumentResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetLegalDocumentRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetLegalDocumentResponse(_message.Message):
    __slots__ = ("legal_document",)
    LEGAL_DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    legal_document: LegalDocument
    def __init__(self, legal_document: _Optional[_Union[LegalDocument, _Mapping]] = ...) -> None: ...

class ListLegalDocumentRequest(_message.Message):
    __slots__ = ("ids", "status", "source_record_id", "ends_before", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_RECORD_ID_FIELD_NUMBER: _ClassVar[int]
    ENDS_BEFORE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    status: DocumentStatus
    source_record_id: str
    ends_before: _timestamp_pb2.Timestamp
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., status: _Optional[_Union[DocumentStatus, str]] = ..., source_record_id: _Optional[str] = ..., ends_before: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListLegalDocumentResponse(_message.Message):
    __slots__ = ("legal_document_list",)
    LEGAL_DOCUMENT_LIST_FIELD_NUMBER: _ClassVar[int]
    legal_document_list: _containers.RepeatedCompositeFieldContainer[LegalDocument]
    def __init__(self, legal_document_list: _Optional[_Iterable[_Union[LegalDocument, _Mapping]]] = ...) -> None: ...

class RegisterSignatureRequest(_message.Message):
    __slots__ = ("id", "file", "signed_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    FILE_FIELD_NUMBER: _ClassVar[int]
    SIGNED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    file: _filemanager_pb2.File
    signed_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., file: _Optional[_Union[_filemanager_pb2.File, _Mapping]] = ..., signed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class RegisterSignatureResponse(_message.Message):
    __slots__ = ("legal_document",)
    LEGAL_DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    legal_document: LegalDocument
    def __init__(self, legal_document: _Optional[_Union[LegalDocument, _Mapping]] = ...) -> None: ...

class RebuildRequest(_message.Message):
    __slots__ = ("id", "template_id", "source", "value", "start_date", "end_date")
    ID_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    START_DATE_FIELD_NUMBER: _ClassVar[int]
    END_DATE_FIELD_NUMBER: _ClassVar[int]
    id: str
    template_id: str
    source: DocumentSource
    value: float
    start_date: _timestamp_pb2.Timestamp
    end_date: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., template_id: _Optional[str] = ..., source: _Optional[_Union[DocumentSource, _Mapping]] = ..., value: _Optional[float] = ..., start_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., end_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class RebuildResponse(_message.Message):
    __slots__ = ("legal_document",)
    LEGAL_DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    legal_document: LegalDocument
    def __init__(self, legal_document: _Optional[_Union[LegalDocument, _Mapping]] = ...) -> None: ...

class CancelRequest(_message.Message):
    __slots__ = ("id", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CancelResponse(_message.Message):
    __slots__ = ("legal_document",)
    LEGAL_DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    legal_document: LegalDocument
    def __init__(self, legal_document: _Optional[_Union[LegalDocument, _Mapping]] = ...) -> None: ...

class PrintRequest(_message.Message):
    __slots__ = ("ids", "report_name")
    IDS_FIELD_NUMBER: _ClassVar[int]
    REPORT_NAME_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    report_name: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., report_name: _Optional[str] = ...) -> None: ...

class PrintResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _report_pb2.Response
    def __init__(self, response: _Optional[_Union[_report_pb2.Response, _Mapping]] = ...) -> None: ...
