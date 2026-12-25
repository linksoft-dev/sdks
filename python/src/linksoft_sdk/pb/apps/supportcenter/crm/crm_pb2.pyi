import datetime

from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CrmProvider(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CRM_PROVIDER_UNSPECIFIED: _ClassVar[CrmProvider]
    CRM_PROVIDER_NATIVE: _ClassVar[CrmProvider]
    CRM_PROVIDER_HUBSPOT: _ClassVar[CrmProvider]
    CRM_PROVIDER_PIPEDRIVE: _ClassVar[CrmProvider]
    CRM_PROVIDER_RD_STATION: _ClassVar[CrmProvider]
    CRM_PROVIDER_SALESFORCE: _ClassVar[CrmProvider]
    CRM_PROVIDER_WEBHOOK: _ClassVar[CrmProvider]

class CrmIdentifyKey(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CRM_IDENTIFY_KEY_UNSPECIFIED: _ClassVar[CrmIdentifyKey]
    CRM_IDENTIFY_KEY_DOCUMENT: _ClassVar[CrmIdentifyKey]
    CRM_IDENTIFY_KEY_EMAIL: _ClassVar[CrmIdentifyKey]
    CRM_IDENTIFY_KEY_PHONE: _ClassVar[CrmIdentifyKey]

class CrmAutoCreate(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CRM_AUTO_CREATE_MANUAL: _ClassVar[CrmAutoCreate]
    CRM_AUTO_CREATE_ON_IDENTIFY: _ClassVar[CrmAutoCreate]
    CRM_AUTO_CREATE_ON_RESOLVE: _ClassVar[CrmAutoCreate]

class CrmLinkState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CRM_LINK_STATE_UNSPECIFIED: _ClassVar[CrmLinkState]
    CRM_LINK_STATE_LINKED: _ClassVar[CrmLinkState]
    CRM_LINK_STATE_SUGGEST: _ClassVar[CrmLinkState]
    CRM_LINK_STATE_NONE: _ClassVar[CrmLinkState]
    CRM_LINK_STATE_ERROR: _ClassVar[CrmLinkState]
    CRM_LINK_STATE_SEND_ONLY: _ClassVar[CrmLinkState]

class CrmLinkOrigin(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CRM_LINK_ORIGIN_UNSPECIFIED: _ClassVar[CrmLinkOrigin]
    CRM_LINK_ORIGIN_DOCUMENT: _ClassVar[CrmLinkOrigin]
    CRM_LINK_ORIGIN_EMAIL: _ClassVar[CrmLinkOrigin]
    CRM_LINK_ORIGIN_PHONE: _ClassVar[CrmLinkOrigin]
    CRM_LINK_ORIGIN_MANUAL: _ClassVar[CrmLinkOrigin]
    CRM_LINK_ORIGIN_CREATED: _ClassVar[CrmLinkOrigin]
    CRM_LINK_ORIGIN_CLIENT: _ClassVar[CrmLinkOrigin]

class CrmActivityMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CRM_ACTIVITY_MODE_SUMMARY: _ClassVar[CrmActivityMode]
    CRM_ACTIVITY_MODE_TRANSCRIPT: _ClassVar[CrmActivityMode]

class CrmActionKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CRM_ACTION_KIND_UNSPECIFIED: _ClassVar[CrmActionKind]
    CRM_ACTION_KIND_CREATE_CONTACT: _ClassVar[CrmActionKind]
    CRM_ACTION_KIND_CREATE_DEAL: _ClassVar[CrmActionKind]
    CRM_ACTION_KIND_LOG_ACTIVITY: _ClassVar[CrmActionKind]
    CRM_ACTION_KIND_CREATE_TASK: _ClassVar[CrmActionKind]
    CRM_ACTION_KIND_EVENT: _ClassVar[CrmActionKind]

class CrmFieldSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CRM_FIELD_SOURCE_UNSPECIFIED: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_DOCUMENT: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_CONTACT_NAME: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_EMAIL: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_PHONE: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_CHANNEL: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_TAGS: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_COMPANY: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_ORIGIN: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_CAMPAIGN: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_AD: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_CLICK_ID: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_UTM_SOURCE: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_UTM_MEDIUM: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_UTM_TERM: _ClassVar[CrmFieldSource]
    CRM_FIELD_SOURCE_UTM_CONTENT: _ClassVar[CrmFieldSource]
CRM_PROVIDER_UNSPECIFIED: CrmProvider
CRM_PROVIDER_NATIVE: CrmProvider
CRM_PROVIDER_HUBSPOT: CrmProvider
CRM_PROVIDER_PIPEDRIVE: CrmProvider
CRM_PROVIDER_RD_STATION: CrmProvider
CRM_PROVIDER_SALESFORCE: CrmProvider
CRM_PROVIDER_WEBHOOK: CrmProvider
CRM_IDENTIFY_KEY_UNSPECIFIED: CrmIdentifyKey
CRM_IDENTIFY_KEY_DOCUMENT: CrmIdentifyKey
CRM_IDENTIFY_KEY_EMAIL: CrmIdentifyKey
CRM_IDENTIFY_KEY_PHONE: CrmIdentifyKey
CRM_AUTO_CREATE_MANUAL: CrmAutoCreate
CRM_AUTO_CREATE_ON_IDENTIFY: CrmAutoCreate
CRM_AUTO_CREATE_ON_RESOLVE: CrmAutoCreate
CRM_LINK_STATE_UNSPECIFIED: CrmLinkState
CRM_LINK_STATE_LINKED: CrmLinkState
CRM_LINK_STATE_SUGGEST: CrmLinkState
CRM_LINK_STATE_NONE: CrmLinkState
CRM_LINK_STATE_ERROR: CrmLinkState
CRM_LINK_STATE_SEND_ONLY: CrmLinkState
CRM_LINK_ORIGIN_UNSPECIFIED: CrmLinkOrigin
CRM_LINK_ORIGIN_DOCUMENT: CrmLinkOrigin
CRM_LINK_ORIGIN_EMAIL: CrmLinkOrigin
CRM_LINK_ORIGIN_PHONE: CrmLinkOrigin
CRM_LINK_ORIGIN_MANUAL: CrmLinkOrigin
CRM_LINK_ORIGIN_CREATED: CrmLinkOrigin
CRM_LINK_ORIGIN_CLIENT: CrmLinkOrigin
CRM_ACTIVITY_MODE_SUMMARY: CrmActivityMode
CRM_ACTIVITY_MODE_TRANSCRIPT: CrmActivityMode
CRM_ACTION_KIND_UNSPECIFIED: CrmActionKind
CRM_ACTION_KIND_CREATE_CONTACT: CrmActionKind
CRM_ACTION_KIND_CREATE_DEAL: CrmActionKind
CRM_ACTION_KIND_LOG_ACTIVITY: CrmActionKind
CRM_ACTION_KIND_CREATE_TASK: CrmActionKind
CRM_ACTION_KIND_EVENT: CrmActionKind
CRM_FIELD_SOURCE_UNSPECIFIED: CrmFieldSource
CRM_FIELD_SOURCE_DOCUMENT: CrmFieldSource
CRM_FIELD_SOURCE_CONTACT_NAME: CrmFieldSource
CRM_FIELD_SOURCE_EMAIL: CrmFieldSource
CRM_FIELD_SOURCE_PHONE: CrmFieldSource
CRM_FIELD_SOURCE_CHANNEL: CrmFieldSource
CRM_FIELD_SOURCE_TAGS: CrmFieldSource
CRM_FIELD_SOURCE_COMPANY: CrmFieldSource
CRM_FIELD_SOURCE_ORIGIN: CrmFieldSource
CRM_FIELD_SOURCE_CAMPAIGN: CrmFieldSource
CRM_FIELD_SOURCE_AD: CrmFieldSource
CRM_FIELD_SOURCE_CLICK_ID: CrmFieldSource
CRM_FIELD_SOURCE_UTM_SOURCE: CrmFieldSource
CRM_FIELD_SOURCE_UTM_MEDIUM: CrmFieldSource
CRM_FIELD_SOURCE_UTM_TERM: CrmFieldSource
CRM_FIELD_SOURCE_UTM_CONTENT: CrmFieldSource

class CrmCapabilities(_message.Message):
    __slots__ = ("search", "companies", "deals", "pipelines", "activities", "tasks", "custom_fields", "events")
    SEARCH_FIELD_NUMBER: _ClassVar[int]
    COMPANIES_FIELD_NUMBER: _ClassVar[int]
    DEALS_FIELD_NUMBER: _ClassVar[int]
    PIPELINES_FIELD_NUMBER: _ClassVar[int]
    ACTIVITIES_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_FIELDS_FIELD_NUMBER: _ClassVar[int]
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    search: bool
    companies: bool
    deals: bool
    pipelines: bool
    activities: bool
    tasks: bool
    custom_fields: bool
    events: bool
    def __init__(self, search: _Optional[bool] = ..., companies: _Optional[bool] = ..., deals: _Optional[bool] = ..., pipelines: _Optional[bool] = ..., activities: _Optional[bool] = ..., tasks: _Optional[bool] = ..., custom_fields: _Optional[bool] = ..., events: _Optional[bool] = ...) -> None: ...

class CrmFieldMapping(_message.Message):
    __slots__ = ("source", "target")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    source: CrmFieldSource
    target: str
    def __init__(self, source: _Optional[_Union[CrmFieldSource, str]] = ..., target: _Optional[str] = ...) -> None: ...

class CrmDepartmentPipeline(_message.Message):
    __slots__ = ("department_id", "pipeline_id")
    DEPARTMENT_ID_FIELD_NUMBER: _ClassVar[int]
    PIPELINE_ID_FIELD_NUMBER: _ClassVar[int]
    department_id: str
    pipeline_id: str
    def __init__(self, department_id: _Optional[str] = ..., pipeline_id: _Optional[str] = ...) -> None: ...

class CrmOperatorUser(_message.Message):
    __slots__ = ("user_id", "crm_user_id")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    CRM_USER_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    crm_user_id: str
    def __init__(self, user_id: _Optional[str] = ..., crm_user_id: _Optional[str] = ...) -> None: ...

class CrmConfig(_message.Message):
    __slots__ = ("id", "provider", "integration_id", "webhook_url", "webhook_secret", "identify_order", "auto_link", "remember_link", "auto_create", "log_on_resolve", "include_internal_notes", "confirm_before_log", "field_mappings", "department_pipelines", "operator_users", "basic_fields")
    ID_FIELD_NUMBER: _ClassVar[int]
    PROVIDER_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    WEBHOOK_URL_FIELD_NUMBER: _ClassVar[int]
    WEBHOOK_SECRET_FIELD_NUMBER: _ClassVar[int]
    IDENTIFY_ORDER_FIELD_NUMBER: _ClassVar[int]
    AUTO_LINK_FIELD_NUMBER: _ClassVar[int]
    REMEMBER_LINK_FIELD_NUMBER: _ClassVar[int]
    AUTO_CREATE_FIELD_NUMBER: _ClassVar[int]
    LOG_ON_RESOLVE_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_INTERNAL_NOTES_FIELD_NUMBER: _ClassVar[int]
    CONFIRM_BEFORE_LOG_FIELD_NUMBER: _ClassVar[int]
    FIELD_MAPPINGS_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_PIPELINES_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_USERS_FIELD_NUMBER: _ClassVar[int]
    BASIC_FIELDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    provider: CrmProvider
    integration_id: str
    webhook_url: str
    webhook_secret: str
    identify_order: _containers.RepeatedScalarFieldContainer[CrmIdentifyKey]
    auto_link: bool
    remember_link: bool
    auto_create: CrmAutoCreate
    log_on_resolve: bool
    include_internal_notes: bool
    confirm_before_log: bool
    field_mappings: _containers.RepeatedCompositeFieldContainer[CrmFieldMapping]
    department_pipelines: _containers.RepeatedCompositeFieldContainer[CrmDepartmentPipeline]
    operator_users: _containers.RepeatedCompositeFieldContainer[CrmOperatorUser]
    basic_fields: _metadata_pb2.BasicFields
    def __init__(self, id: _Optional[str] = ..., provider: _Optional[_Union[CrmProvider, str]] = ..., integration_id: _Optional[str] = ..., webhook_url: _Optional[str] = ..., webhook_secret: _Optional[str] = ..., identify_order: _Optional[_Iterable[_Union[CrmIdentifyKey, str]]] = ..., auto_link: _Optional[bool] = ..., remember_link: _Optional[bool] = ..., auto_create: _Optional[_Union[CrmAutoCreate, str]] = ..., log_on_resolve: _Optional[bool] = ..., include_internal_notes: _Optional[bool] = ..., confirm_before_log: _Optional[bool] = ..., field_mappings: _Optional[_Iterable[_Union[CrmFieldMapping, _Mapping]]] = ..., department_pipelines: _Optional[_Iterable[_Union[CrmDepartmentPipeline, _Mapping]]] = ..., operator_users: _Optional[_Iterable[_Union[CrmOperatorUser, _Mapping]]] = ..., basic_fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ...) -> None: ...

class CrmConnection(_message.Message):
    __slots__ = ("id", "name", "connected")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CONNECTED_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    connected: bool
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., connected: _Optional[bool] = ...) -> None: ...

class CrmProviderInfo(_message.Message):
    __slots__ = ("provider", "name", "description", "capabilities", "integration_service", "connections", "available", "unavailable_reason")
    PROVIDER_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_SERVICE_FIELD_NUMBER: _ClassVar[int]
    CONNECTIONS_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABLE_REASON_FIELD_NUMBER: _ClassVar[int]
    provider: CrmProvider
    name: str
    description: str
    capabilities: CrmCapabilities
    integration_service: str
    connections: _containers.RepeatedCompositeFieldContainer[CrmConnection]
    available: bool
    unavailable_reason: str
    def __init__(self, provider: _Optional[_Union[CrmProvider, str]] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., capabilities: _Optional[_Union[CrmCapabilities, _Mapping]] = ..., integration_service: _Optional[str] = ..., connections: _Optional[_Iterable[_Union[CrmConnection, _Mapping]]] = ..., available: _Optional[bool] = ..., unavailable_reason: _Optional[str] = ...) -> None: ...

class GetCrmConfigRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetCrmConfigResponse(_message.Message):
    __slots__ = ("config", "providers")
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    PROVIDERS_FIELD_NUMBER: _ClassVar[int]
    config: CrmConfig
    providers: _containers.RepeatedCompositeFieldContainer[CrmProviderInfo]
    def __init__(self, config: _Optional[_Union[CrmConfig, _Mapping]] = ..., providers: _Optional[_Iterable[_Union[CrmProviderInfo, _Mapping]]] = ...) -> None: ...

class UpdateCrmConfigRequest(_message.Message):
    __slots__ = ("config",)
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    config: CrmConfig
    def __init__(self, config: _Optional[_Union[CrmConfig, _Mapping]] = ...) -> None: ...

class UpdateCrmConfigResponse(_message.Message):
    __slots__ = ("config",)
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    config: CrmConfig
    def __init__(self, config: _Optional[_Union[CrmConfig, _Mapping]] = ...) -> None: ...

class TestCrmConnectionRequest(_message.Message):
    __slots__ = ("config",)
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    config: CrmConfig
    def __init__(self, config: _Optional[_Union[CrmConfig, _Mapping]] = ...) -> None: ...

class TestCrmConnectionResponse(_message.Message):
    __slots__ = ("ok", "message", "capabilities", "pending_sent")
    OK_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    PENDING_SENT_FIELD_NUMBER: _ClassVar[int]
    ok: bool
    message: str
    capabilities: CrmCapabilities
    pending_sent: int
    def __init__(self, ok: _Optional[bool] = ..., message: _Optional[str] = ..., capabilities: _Optional[_Union[CrmCapabilities, _Mapping]] = ..., pending_sent: _Optional[int] = ...) -> None: ...

class CrmStage(_message.Message):
    __slots__ = ("id", "name")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class CrmPipeline(_message.Message):
    __slots__ = ("id", "name", "stages")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    STAGES_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    stages: _containers.RepeatedCompositeFieldContainer[CrmStage]
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., stages: _Optional[_Iterable[_Union[CrmStage, _Mapping]]] = ...) -> None: ...

class CrmUser(_message.Message):
    __slots__ = ("id", "name", "email")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    email: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ...) -> None: ...

class CrmFieldOption(_message.Message):
    __slots__ = ("value", "label")
    VALUE_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    value: str
    label: str
    def __init__(self, value: _Optional[str] = ..., label: _Optional[str] = ...) -> None: ...

class CrmField(_message.Message):
    __slots__ = ("entity", "key", "label", "type", "required", "options", "custom")
    ENTITY_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_FIELD_NUMBER: _ClassVar[int]
    OPTIONS_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_FIELD_NUMBER: _ClassVar[int]
    entity: str
    key: str
    label: str
    type: str
    required: bool
    options: _containers.RepeatedCompositeFieldContainer[CrmFieldOption]
    custom: bool
    def __init__(self, entity: _Optional[str] = ..., key: _Optional[str] = ..., label: _Optional[str] = ..., type: _Optional[str] = ..., required: _Optional[bool] = ..., options: _Optional[_Iterable[_Union[CrmFieldOption, _Mapping]]] = ..., custom: _Optional[bool] = ...) -> None: ...

class GetCrmCatalogRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetCrmCatalogResponse(_message.Message):
    __slots__ = ("pipelines", "users", "fields")
    PIPELINES_FIELD_NUMBER: _ClassVar[int]
    USERS_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    pipelines: _containers.RepeatedCompositeFieldContainer[CrmPipeline]
    users: _containers.RepeatedCompositeFieldContainer[CrmUser]
    fields: _containers.RepeatedCompositeFieldContainer[CrmField]
    def __init__(self, pipelines: _Optional[_Iterable[_Union[CrmPipeline, _Mapping]]] = ..., users: _Optional[_Iterable[_Union[CrmUser, _Mapping]]] = ..., fields: _Optional[_Iterable[_Union[CrmField, _Mapping]]] = ...) -> None: ...

class CrmContact(_message.Message):
    __slots__ = ("id", "name", "email", "phone", "document", "company_id", "company_name", "owner_name", "last_activity_at", "last_activity_type", "matched", "url")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    COMPANY_ID_FIELD_NUMBER: _ClassVar[int]
    COMPANY_NAME_FIELD_NUMBER: _ClassVar[int]
    OWNER_NAME_FIELD_NUMBER: _ClassVar[int]
    LAST_ACTIVITY_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_ACTIVITY_TYPE_FIELD_NUMBER: _ClassVar[int]
    MATCHED_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    email: str
    phone: str
    document: str
    company_id: str
    company_name: str
    owner_name: str
    last_activity_at: _timestamp_pb2.Timestamp
    last_activity_type: str
    matched: _containers.RepeatedScalarFieldContainer[CrmIdentifyKey]
    url: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ..., phone: _Optional[str] = ..., document: _Optional[str] = ..., company_id: _Optional[str] = ..., company_name: _Optional[str] = ..., owner_name: _Optional[str] = ..., last_activity_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_activity_type: _Optional[str] = ..., matched: _Optional[_Iterable[_Union[CrmIdentifyKey, str]]] = ..., url: _Optional[str] = ...) -> None: ...

class CrmCompany(_message.Message):
    __slots__ = ("id", "name", "document", "url")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    document: str
    url: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., document: _Optional[str] = ..., url: _Optional[str] = ...) -> None: ...

class CrmDeal(_message.Message):
    __slots__ = ("id", "title", "amount", "currency", "pipeline_id", "pipeline_name", "stage_id", "stage_name", "stage_index", "stage_count", "owner_name", "close_date", "url")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    PIPELINE_ID_FIELD_NUMBER: _ClassVar[int]
    PIPELINE_NAME_FIELD_NUMBER: _ClassVar[int]
    STAGE_ID_FIELD_NUMBER: _ClassVar[int]
    STAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    STAGE_INDEX_FIELD_NUMBER: _ClassVar[int]
    STAGE_COUNT_FIELD_NUMBER: _ClassVar[int]
    OWNER_NAME_FIELD_NUMBER: _ClassVar[int]
    CLOSE_DATE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    amount: float
    currency: str
    pipeline_id: str
    pipeline_name: str
    stage_id: str
    stage_name: str
    stage_index: int
    stage_count: int
    owner_name: str
    close_date: _timestamp_pb2.Timestamp
    url: str
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., amount: _Optional[float] = ..., currency: _Optional[str] = ..., pipeline_id: _Optional[str] = ..., pipeline_name: _Optional[str] = ..., stage_id: _Optional[str] = ..., stage_name: _Optional[str] = ..., stage_index: _Optional[int] = ..., stage_count: _Optional[int] = ..., owner_name: _Optional[str] = ..., close_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., url: _Optional[str] = ...) -> None: ...

class CrmActivity(_message.Message):
    __slots__ = ("id", "type", "subject", "text", "at", "owner_name", "url")
    ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    OWNER_NAME_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    id: str
    type: str
    subject: str
    text: str
    at: _timestamp_pb2.Timestamp
    owner_name: str
    url: str
    def __init__(self, id: _Optional[str] = ..., type: _Optional[str] = ..., subject: _Optional[str] = ..., text: _Optional[str] = ..., at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., owner_name: _Optional[str] = ..., url: _Optional[str] = ...) -> None: ...

class CrmPendingAction(_message.Message):
    __slots__ = ("id", "kind", "description", "created_at", "error", "attempts")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    ATTEMPTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: CrmActionKind
    description: str
    created_at: _timestamp_pb2.Timestamp
    error: str
    attempts: int
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[_Union[CrmActionKind, str]] = ..., description: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., error: _Optional[str] = ..., attempts: _Optional[int] = ...) -> None: ...

class CrmCaseEvent(_message.Message):
    __slots__ = ("name", "at")
    NAME_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    name: str
    at: _timestamp_pb2.Timestamp
    def __init__(self, name: _Optional[str] = ..., at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CrmSearchKeys(_message.Message):
    __slots__ = ("document", "email", "phone")
    DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    document: str
    email: str
    phone: str
    def __init__(self, document: _Optional[str] = ..., email: _Optional[str] = ..., phone: _Optional[str] = ...) -> None: ...

class CrmResolveRules(_message.Message):
    __slots__ = ("log_on_resolve", "confirm_before_log", "include_internal_notes", "auto_create", "remember_link")
    LOG_ON_RESOLVE_FIELD_NUMBER: _ClassVar[int]
    CONFIRM_BEFORE_LOG_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_INTERNAL_NOTES_FIELD_NUMBER: _ClassVar[int]
    AUTO_CREATE_FIELD_NUMBER: _ClassVar[int]
    REMEMBER_LINK_FIELD_NUMBER: _ClassVar[int]
    log_on_resolve: bool
    confirm_before_log: bool
    include_internal_notes: bool
    auto_create: CrmAutoCreate
    remember_link: bool
    def __init__(self, log_on_resolve: _Optional[bool] = ..., confirm_before_log: _Optional[bool] = ..., include_internal_notes: _Optional[bool] = ..., auto_create: _Optional[_Union[CrmAutoCreate, str]] = ..., remember_link: _Optional[bool] = ...) -> None: ...

class CrmCaseContext(_message.Message):
    __slots__ = ("state", "provider", "provider_name", "capabilities", "contact", "link_origin", "linked_at", "company", "deals", "activities", "candidates", "search_keys", "pending", "events", "error", "rules", "client_name", "synced_at", "pipeline_id")
    STATE_FIELD_NUMBER: _ClassVar[int]
    PROVIDER_FIELD_NUMBER: _ClassVar[int]
    PROVIDER_NAME_FIELD_NUMBER: _ClassVar[int]
    CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    CONTACT_FIELD_NUMBER: _ClassVar[int]
    LINK_ORIGIN_FIELD_NUMBER: _ClassVar[int]
    LINKED_AT_FIELD_NUMBER: _ClassVar[int]
    COMPANY_FIELD_NUMBER: _ClassVar[int]
    DEALS_FIELD_NUMBER: _ClassVar[int]
    ACTIVITIES_FIELD_NUMBER: _ClassVar[int]
    CANDIDATES_FIELD_NUMBER: _ClassVar[int]
    SEARCH_KEYS_FIELD_NUMBER: _ClassVar[int]
    PENDING_FIELD_NUMBER: _ClassVar[int]
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    RULES_FIELD_NUMBER: _ClassVar[int]
    CLIENT_NAME_FIELD_NUMBER: _ClassVar[int]
    SYNCED_AT_FIELD_NUMBER: _ClassVar[int]
    PIPELINE_ID_FIELD_NUMBER: _ClassVar[int]
    state: CrmLinkState
    provider: CrmProvider
    provider_name: str
    capabilities: CrmCapabilities
    contact: CrmContact
    link_origin: CrmLinkOrigin
    linked_at: _timestamp_pb2.Timestamp
    company: CrmCompany
    deals: _containers.RepeatedCompositeFieldContainer[CrmDeal]
    activities: _containers.RepeatedCompositeFieldContainer[CrmActivity]
    candidates: _containers.RepeatedCompositeFieldContainer[CrmContact]
    search_keys: CrmSearchKeys
    pending: _containers.RepeatedCompositeFieldContainer[CrmPendingAction]
    events: _containers.RepeatedCompositeFieldContainer[CrmCaseEvent]
    error: str
    rules: CrmResolveRules
    client_name: str
    synced_at: _timestamp_pb2.Timestamp
    pipeline_id: str
    def __init__(self, state: _Optional[_Union[CrmLinkState, str]] = ..., provider: _Optional[_Union[CrmProvider, str]] = ..., provider_name: _Optional[str] = ..., capabilities: _Optional[_Union[CrmCapabilities, _Mapping]] = ..., contact: _Optional[_Union[CrmContact, _Mapping]] = ..., link_origin: _Optional[_Union[CrmLinkOrigin, str]] = ..., linked_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., company: _Optional[_Union[CrmCompany, _Mapping]] = ..., deals: _Optional[_Iterable[_Union[CrmDeal, _Mapping]]] = ..., activities: _Optional[_Iterable[_Union[CrmActivity, _Mapping]]] = ..., candidates: _Optional[_Iterable[_Union[CrmContact, _Mapping]]] = ..., search_keys: _Optional[_Union[CrmSearchKeys, _Mapping]] = ..., pending: _Optional[_Iterable[_Union[CrmPendingAction, _Mapping]]] = ..., events: _Optional[_Iterable[_Union[CrmCaseEvent, _Mapping]]] = ..., error: _Optional[str] = ..., rules: _Optional[_Union[CrmResolveRules, _Mapping]] = ..., client_name: _Optional[str] = ..., synced_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., pipeline_id: _Optional[str] = ...) -> None: ...

class GetCrmCaseContextRequest(_message.Message):
    __slots__ = ("case_id",)
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    def __init__(self, case_id: _Optional[str] = ...) -> None: ...

class GetCrmCaseContextResponse(_message.Message):
    __slots__ = ("context",)
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    context: CrmCaseContext
    def __init__(self, context: _Optional[_Union[CrmCaseContext, _Mapping]] = ...) -> None: ...

class SearchCrmContactsRequest(_message.Message):
    __slots__ = ("case_id", "query")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    query: str
    def __init__(self, case_id: _Optional[str] = ..., query: _Optional[str] = ...) -> None: ...

class SearchCrmContactsResponse(_message.Message):
    __slots__ = ("contacts",)
    CONTACTS_FIELD_NUMBER: _ClassVar[int]
    contacts: _containers.RepeatedCompositeFieldContainer[CrmContact]
    def __init__(self, contacts: _Optional[_Iterable[_Union[CrmContact, _Mapping]]] = ...) -> None: ...

class LinkCrmContactRequest(_message.Message):
    __slots__ = ("case_id", "contact")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    CONTACT_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    contact: CrmContact
    def __init__(self, case_id: _Optional[str] = ..., contact: _Optional[_Union[CrmContact, _Mapping]] = ...) -> None: ...

class LinkCrmContactResponse(_message.Message):
    __slots__ = ("context",)
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    context: CrmCaseContext
    def __init__(self, context: _Optional[_Union[CrmCaseContext, _Mapping]] = ...) -> None: ...

class CreateCrmContactRequest(_message.Message):
    __slots__ = ("case_id", "name", "email", "phone", "document", "company_name")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    COMPANY_NAME_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    name: str
    email: str
    phone: str
    document: str
    company_name: str
    def __init__(self, case_id: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ..., phone: _Optional[str] = ..., document: _Optional[str] = ..., company_name: _Optional[str] = ...) -> None: ...

class CreateCrmContactResponse(_message.Message):
    __slots__ = ("context", "queued")
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    QUEUED_FIELD_NUMBER: _ClassVar[int]
    context: CrmCaseContext
    queued: bool
    def __init__(self, context: _Optional[_Union[CrmCaseContext, _Mapping]] = ..., queued: _Optional[bool] = ...) -> None: ...

class CreateCrmDealRequest(_message.Message):
    __slots__ = ("case_id", "title", "amount", "close_date", "pipeline_id", "stage_id", "owner_id", "custom_fields", "attach_conversation")
    class CustomFieldsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    CLOSE_DATE_FIELD_NUMBER: _ClassVar[int]
    PIPELINE_ID_FIELD_NUMBER: _ClassVar[int]
    STAGE_ID_FIELD_NUMBER: _ClassVar[int]
    OWNER_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_FIELDS_FIELD_NUMBER: _ClassVar[int]
    ATTACH_CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    title: str
    amount: float
    close_date: _timestamp_pb2.Timestamp
    pipeline_id: str
    stage_id: str
    owner_id: str
    custom_fields: _containers.ScalarMap[str, str]
    attach_conversation: bool
    def __init__(self, case_id: _Optional[str] = ..., title: _Optional[str] = ..., amount: _Optional[float] = ..., close_date: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., pipeline_id: _Optional[str] = ..., stage_id: _Optional[str] = ..., owner_id: _Optional[str] = ..., custom_fields: _Optional[_Mapping[str, str]] = ..., attach_conversation: _Optional[bool] = ...) -> None: ...

class CreateCrmDealResponse(_message.Message):
    __slots__ = ("context", "deal", "queued")
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    DEAL_FIELD_NUMBER: _ClassVar[int]
    QUEUED_FIELD_NUMBER: _ClassVar[int]
    context: CrmCaseContext
    deal: CrmDeal
    queued: bool
    def __init__(self, context: _Optional[_Union[CrmCaseContext, _Mapping]] = ..., deal: _Optional[_Union[CrmDeal, _Mapping]] = ..., queued: _Optional[bool] = ...) -> None: ...

class LogCrmActivityRequest(_message.Message):
    __slots__ = ("case_id", "mode", "text", "result", "deal_id", "stage_id", "on_resolve")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    RESULT_FIELD_NUMBER: _ClassVar[int]
    DEAL_ID_FIELD_NUMBER: _ClassVar[int]
    STAGE_ID_FIELD_NUMBER: _ClassVar[int]
    ON_RESOLVE_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    mode: CrmActivityMode
    text: str
    result: str
    deal_id: str
    stage_id: str
    on_resolve: bool
    def __init__(self, case_id: _Optional[str] = ..., mode: _Optional[_Union[CrmActivityMode, str]] = ..., text: _Optional[str] = ..., result: _Optional[str] = ..., deal_id: _Optional[str] = ..., stage_id: _Optional[str] = ..., on_resolve: _Optional[bool] = ...) -> None: ...

class LogCrmActivityResponse(_message.Message):
    __slots__ = ("context", "queued")
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    QUEUED_FIELD_NUMBER: _ClassVar[int]
    context: CrmCaseContext
    queued: bool
    def __init__(self, context: _Optional[_Union[CrmCaseContext, _Mapping]] = ..., queued: _Optional[bool] = ...) -> None: ...

class CreateCrmTaskRequest(_message.Message):
    __slots__ = ("case_id", "title", "due_at", "owner_id", "deal_id", "notes")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DUE_AT_FIELD_NUMBER: _ClassVar[int]
    OWNER_ID_FIELD_NUMBER: _ClassVar[int]
    DEAL_ID_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    title: str
    due_at: _timestamp_pb2.Timestamp
    owner_id: str
    deal_id: str
    notes: str
    def __init__(self, case_id: _Optional[str] = ..., title: _Optional[str] = ..., due_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., owner_id: _Optional[str] = ..., deal_id: _Optional[str] = ..., notes: _Optional[str] = ...) -> None: ...

class CreateCrmTaskResponse(_message.Message):
    __slots__ = ("context", "queued")
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    QUEUED_FIELD_NUMBER: _ClassVar[int]
    context: CrmCaseContext
    queued: bool
    def __init__(self, context: _Optional[_Union[CrmCaseContext, _Mapping]] = ..., queued: _Optional[bool] = ...) -> None: ...

class RetryCrmPendingRequest(_message.Message):
    __slots__ = ("case_id",)
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    def __init__(self, case_id: _Optional[str] = ...) -> None: ...

class RetryCrmPendingResponse(_message.Message):
    __slots__ = ("sent", "failed", "context")
    SENT_FIELD_NUMBER: _ClassVar[int]
    FAILED_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    sent: int
    failed: int
    context: CrmCaseContext
    def __init__(self, sent: _Optional[int] = ..., failed: _Optional[int] = ..., context: _Optional[_Union[CrmCaseContext, _Mapping]] = ...) -> None: ...

class CrmDealSuggestion(_message.Message):
    __slots__ = ("title", "amount", "interaction_id", "url", "product_id")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    INTERACTION_ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    title: str
    amount: float
    interaction_id: str
    url: str
    product_id: str
    def __init__(self, title: _Optional[str] = ..., amount: _Optional[float] = ..., interaction_id: _Optional[str] = ..., url: _Optional[str] = ..., product_id: _Optional[str] = ...) -> None: ...

class SuggestCrmDealRequest(_message.Message):
    __slots__ = ("case_id",)
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    def __init__(self, case_id: _Optional[str] = ...) -> None: ...

class SuggestCrmDealResponse(_message.Message):
    __slots__ = ("suggestion",)
    SUGGESTION_FIELD_NUMBER: _ClassVar[int]
    suggestion: CrmDealSuggestion
    def __init__(self, suggestion: _Optional[_Union[CrmDealSuggestion, _Mapping]] = ...) -> None: ...
