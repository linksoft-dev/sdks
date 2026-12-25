import datetime

from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from linksoft_sdk.pb.apps.message import message_pb2 as _message_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class VisitorStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    VISITOR_STATUS_UNSPECIFIED: _ClassVar[VisitorStatus]
    VISITOR_STATUS_ONLINE: _ClassVar[VisitorStatus]
    VISITOR_STATUS_OFFLINE: _ClassVar[VisitorStatus]
    VISITOR_STATUS_IN_CONVERSATION: _ClassVar[VisitorStatus]
    VISITOR_STATUS_WAITING: _ClassVar[VisitorStatus]
    VISITOR_STATUS_AWAY: _ClassVar[VisitorStatus]

class VisitorChannel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    VISITOR_CHANNEL_UNSPECIFIED: _ClassVar[VisitorChannel]
    VISITOR_CHANNEL_WEB: _ClassVar[VisitorChannel]
    VISITOR_CHANNEL_WHATSAPP: _ClassVar[VisitorChannel]
    VISITOR_CHANNEL_EMAIL: _ClassVar[VisitorChannel]
    VISITOR_CHANNEL_TELEGRAM: _ClassVar[VisitorChannel]
    VISITOR_CHANNEL_FACEBOOK: _ClassVar[VisitorChannel]
    VISITOR_CHANNEL_INSTAGRAM: _ClassVar[VisitorChannel]
    VISITOR_CHANNEL_PHONE: _ClassVar[VisitorChannel]
    VISITOR_CHANNEL_SMS: _ClassVar[VisitorChannel]

class VisitorTrafficSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    VISITOR_TRAFFIC_SOURCE_UNSPECIFIED: _ClassVar[VisitorTrafficSource]
    VISITOR_TRAFFIC_SOURCE_ORGANIC_SEARCH: _ClassVar[VisitorTrafficSource]
    VISITOR_TRAFFIC_SOURCE_PAID: _ClassVar[VisitorTrafficSource]
    VISITOR_TRAFFIC_SOURCE_REFERRAL: _ClassVar[VisitorTrafficSource]
    VISITOR_TRAFFIC_SOURCE_EMAIL: _ClassVar[VisitorTrafficSource]
    VISITOR_TRAFFIC_SOURCE_DIRECT: _ClassVar[VisitorTrafficSource]

class MergeConfidence(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MERGE_CONFIDENCE_UNSPECIFIED: _ClassVar[MergeConfidence]
    MERGE_CONFIDENCE_HIGH: _ClassVar[MergeConfidence]
    MERGE_CONFIDENCE_MEDIUM: _ClassVar[MergeConfidence]
    MERGE_CONFIDENCE_LOW: _ClassVar[MergeConfidence]
VISITOR_STATUS_UNSPECIFIED: VisitorStatus
VISITOR_STATUS_ONLINE: VisitorStatus
VISITOR_STATUS_OFFLINE: VisitorStatus
VISITOR_STATUS_IN_CONVERSATION: VisitorStatus
VISITOR_STATUS_WAITING: VisitorStatus
VISITOR_STATUS_AWAY: VisitorStatus
VISITOR_CHANNEL_UNSPECIFIED: VisitorChannel
VISITOR_CHANNEL_WEB: VisitorChannel
VISITOR_CHANNEL_WHATSAPP: VisitorChannel
VISITOR_CHANNEL_EMAIL: VisitorChannel
VISITOR_CHANNEL_TELEGRAM: VisitorChannel
VISITOR_CHANNEL_FACEBOOK: VisitorChannel
VISITOR_CHANNEL_INSTAGRAM: VisitorChannel
VISITOR_CHANNEL_PHONE: VisitorChannel
VISITOR_CHANNEL_SMS: VisitorChannel
VISITOR_TRAFFIC_SOURCE_UNSPECIFIED: VisitorTrafficSource
VISITOR_TRAFFIC_SOURCE_ORGANIC_SEARCH: VisitorTrafficSource
VISITOR_TRAFFIC_SOURCE_PAID: VisitorTrafficSource
VISITOR_TRAFFIC_SOURCE_REFERRAL: VisitorTrafficSource
VISITOR_TRAFFIC_SOURCE_EMAIL: VisitorTrafficSource
VISITOR_TRAFFIC_SOURCE_DIRECT: VisitorTrafficSource
MERGE_CONFIDENCE_UNSPECIFIED: MergeConfidence
MERGE_CONFIDENCE_HIGH: MergeConfidence
MERGE_CONFIDENCE_MEDIUM: MergeConfidence
MERGE_CONFIDENCE_LOW: MergeConfidence

class VisitorPageView(_message.Message):
    __slots__ = ("url", "title", "started_at")
    URL_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    url: str
    title: str
    started_at: _timestamp_pb2.Timestamp
    def __init__(self, url: _Optional[str] = ..., title: _Optional[str] = ..., started_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CustomDataField(_message.Message):
    __slots__ = ("title", "content", "link", "key")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    LINK_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    title: str
    content: str
    link: str
    key: str
    def __init__(self, title: _Optional[str] = ..., content: _Optional[str] = ..., link: _Optional[str] = ..., key: _Optional[str] = ...) -> None: ...

class ChannelIdentity(_message.Message):
    __slots__ = ("channel", "external_id", "display_name", "first_seen_at", "last_seen_at", "verified")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    EXTERNAL_ID_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    FIRST_SEEN_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_SEEN_AT_FIELD_NUMBER: _ClassVar[int]
    VERIFIED_FIELD_NUMBER: _ClassVar[int]
    channel: _message_pb2.Channel
    external_id: str
    display_name: str
    first_seen_at: _timestamp_pb2.Timestamp
    last_seen_at: _timestamp_pb2.Timestamp
    verified: bool
    def __init__(self, channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., external_id: _Optional[str] = ..., display_name: _Optional[str] = ..., first_seen_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_seen_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., verified: _Optional[bool] = ...) -> None: ...

class MergeSignal(_message.Message):
    __slots__ = ("kind", "confidence", "description")
    KIND_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    kind: str
    confidence: MergeConfidence
    description: str
    def __init__(self, kind: _Optional[str] = ..., confidence: _Optional[_Union[MergeConfidence, str]] = ..., description: _Optional[str] = ...) -> None: ...

class VisitorMergeAudit(_message.Message):
    __slots__ = ("id", "target_visitor_id", "source_visitor_id", "merged_by_user_id", "merged_by_user_name", "merged_at", "signals", "is_reverted", "reverted_by_user_id", "reverted_at", "revert_window_until", "cases_migrated_count", "basic_fields", "migrated_case_ids")
    ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    MERGED_BY_USER_ID_FIELD_NUMBER: _ClassVar[int]
    MERGED_BY_USER_NAME_FIELD_NUMBER: _ClassVar[int]
    MERGED_AT_FIELD_NUMBER: _ClassVar[int]
    SIGNALS_FIELD_NUMBER: _ClassVar[int]
    IS_REVERTED_FIELD_NUMBER: _ClassVar[int]
    REVERTED_BY_USER_ID_FIELD_NUMBER: _ClassVar[int]
    REVERTED_AT_FIELD_NUMBER: _ClassVar[int]
    REVERT_WINDOW_UNTIL_FIELD_NUMBER: _ClassVar[int]
    CASES_MIGRATED_COUNT_FIELD_NUMBER: _ClassVar[int]
    BASIC_FIELDS_FIELD_NUMBER: _ClassVar[int]
    MIGRATED_CASE_IDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    target_visitor_id: str
    source_visitor_id: str
    merged_by_user_id: str
    merged_by_user_name: str
    merged_at: _timestamp_pb2.Timestamp
    signals: _containers.RepeatedCompositeFieldContainer[MergeSignal]
    is_reverted: bool
    reverted_by_user_id: str
    reverted_at: _timestamp_pb2.Timestamp
    revert_window_until: _timestamp_pb2.Timestamp
    cases_migrated_count: int
    basic_fields: _metadata_pb2.BasicFields
    migrated_case_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., target_visitor_id: _Optional[str] = ..., source_visitor_id: _Optional[str] = ..., merged_by_user_id: _Optional[str] = ..., merged_by_user_name: _Optional[str] = ..., merged_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., signals: _Optional[_Iterable[_Union[MergeSignal, _Mapping]]] = ..., is_reverted: _Optional[bool] = ..., reverted_by_user_id: _Optional[str] = ..., reverted_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., revert_window_until: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., cases_migrated_count: _Optional[int] = ..., basic_fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., migrated_case_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class MergeSuggestion(_message.Message):
    __slots__ = ("candidate_visitor_id", "candidate_visitor_name", "last_channel", "last_activity_at", "last_message_preview", "confidence", "signals")
    CANDIDATE_VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    CANDIDATE_VISITOR_NAME_FIELD_NUMBER: _ClassVar[int]
    LAST_CHANNEL_FIELD_NUMBER: _ClassVar[int]
    LAST_ACTIVITY_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_PREVIEW_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    SIGNALS_FIELD_NUMBER: _ClassVar[int]
    candidate_visitor_id: str
    candidate_visitor_name: str
    last_channel: _message_pb2.Channel
    last_activity_at: _timestamp_pb2.Timestamp
    last_message_preview: str
    confidence: str
    signals: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, candidate_visitor_id: _Optional[str] = ..., candidate_visitor_name: _Optional[str] = ..., last_channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., last_activity_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_message_preview: _Optional[str] = ..., confidence: _Optional[str] = ..., signals: _Optional[_Iterable[str]] = ...) -> None: ...

class VisitorCaseOperator(_message.Message):
    __slots__ = ("id", "name")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class Visitor(_message.Message):
    __slots__ = ("id", "external_id", "name", "email", "phone", "person_id", "status", "channel", "current_page", "current_page_title", "referrer", "ip", "user_agent", "browser", "os", "device", "country", "city", "language", "timezone", "custom_data", "custom_fields", "visit_count", "page_views", "conversation_count", "unread_count", "first_seen_at", "last_activity", "created_at", "updated_at", "tags", "widget_config_id", "active_conversation_id", "company", "description", "basic_fields", "channel_identities", "merged_into_id", "merged_at", "session_started_at", "person_name", "avatar_url", "blocked", "blocked_at", "traffic_source", "traffic_source_name", "utm_source", "utm_medium", "utm_campaign", "landing_page", "session_pages", "invite_shown_at", "last_interaction_at", "open_case_id", "open_case_number", "region", "open_case_operator_id", "open_case_operator_name", "page_hidden", "open_case_joined_operators", "email_verified", "skip_triage_and_csat", "skip_triage", "skip_csat")
    class CustomFieldsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    EXTERNAL_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    CURRENT_PAGE_FIELD_NUMBER: _ClassVar[int]
    CURRENT_PAGE_TITLE_FIELD_NUMBER: _ClassVar[int]
    REFERRER_FIELD_NUMBER: _ClassVar[int]
    IP_FIELD_NUMBER: _ClassVar[int]
    USER_AGENT_FIELD_NUMBER: _ClassVar[int]
    BROWSER_FIELD_NUMBER: _ClassVar[int]
    OS_FIELD_NUMBER: _ClassVar[int]
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_FIELD_NUMBER: _ClassVar[int]
    CITY_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    TIMEZONE_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_DATA_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_FIELDS_FIELD_NUMBER: _ClassVar[int]
    VISIT_COUNT_FIELD_NUMBER: _ClassVar[int]
    PAGE_VIEWS_FIELD_NUMBER: _ClassVar[int]
    CONVERSATION_COUNT_FIELD_NUMBER: _ClassVar[int]
    UNREAD_COUNT_FIELD_NUMBER: _ClassVar[int]
    FIRST_SEEN_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_ACTIVITY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    WIDGET_CONFIG_ID_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    COMPANY_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    BASIC_FIELDS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_IDENTITIES_FIELD_NUMBER: _ClassVar[int]
    MERGED_INTO_ID_FIELD_NUMBER: _ClassVar[int]
    MERGED_AT_FIELD_NUMBER: _ClassVar[int]
    SESSION_STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    PERSON_NAME_FIELD_NUMBER: _ClassVar[int]
    AVATAR_URL_FIELD_NUMBER: _ClassVar[int]
    BLOCKED_FIELD_NUMBER: _ClassVar[int]
    BLOCKED_AT_FIELD_NUMBER: _ClassVar[int]
    TRAFFIC_SOURCE_FIELD_NUMBER: _ClassVar[int]
    TRAFFIC_SOURCE_NAME_FIELD_NUMBER: _ClassVar[int]
    UTM_SOURCE_FIELD_NUMBER: _ClassVar[int]
    UTM_MEDIUM_FIELD_NUMBER: _ClassVar[int]
    UTM_CAMPAIGN_FIELD_NUMBER: _ClassVar[int]
    LANDING_PAGE_FIELD_NUMBER: _ClassVar[int]
    SESSION_PAGES_FIELD_NUMBER: _ClassVar[int]
    INVITE_SHOWN_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_INTERACTION_AT_FIELD_NUMBER: _ClassVar[int]
    OPEN_CASE_ID_FIELD_NUMBER: _ClassVar[int]
    OPEN_CASE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    REGION_FIELD_NUMBER: _ClassVar[int]
    OPEN_CASE_OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    OPEN_CASE_OPERATOR_NAME_FIELD_NUMBER: _ClassVar[int]
    PAGE_HIDDEN_FIELD_NUMBER: _ClassVar[int]
    OPEN_CASE_JOINED_OPERATORS_FIELD_NUMBER: _ClassVar[int]
    EMAIL_VERIFIED_FIELD_NUMBER: _ClassVar[int]
    SKIP_TRIAGE_AND_CSAT_FIELD_NUMBER: _ClassVar[int]
    SKIP_TRIAGE_FIELD_NUMBER: _ClassVar[int]
    SKIP_CSAT_FIELD_NUMBER: _ClassVar[int]
    id: str
    external_id: str
    name: str
    email: str
    phone: str
    person_id: str
    status: VisitorStatus
    channel: VisitorChannel
    current_page: str
    current_page_title: str
    referrer: str
    ip: str
    user_agent: str
    browser: str
    os: str
    device: str
    country: str
    city: str
    language: str
    timezone: str
    custom_data: _containers.RepeatedCompositeFieldContainer[CustomDataField]
    custom_fields: _containers.ScalarMap[str, str]
    visit_count: int
    page_views: int
    conversation_count: int
    unread_count: int
    first_seen_at: _timestamp_pb2.Timestamp
    last_activity: _timestamp_pb2.Timestamp
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    tags: _containers.RepeatedScalarFieldContainer[str]
    widget_config_id: str
    active_conversation_id: str
    company: str
    description: str
    basic_fields: _metadata_pb2.BasicFields
    channel_identities: _containers.RepeatedCompositeFieldContainer[ChannelIdentity]
    merged_into_id: str
    merged_at: _timestamp_pb2.Timestamp
    session_started_at: _timestamp_pb2.Timestamp
    person_name: str
    avatar_url: str
    blocked: bool
    blocked_at: _timestamp_pb2.Timestamp
    traffic_source: VisitorTrafficSource
    traffic_source_name: str
    utm_source: str
    utm_medium: str
    utm_campaign: str
    landing_page: str
    session_pages: _containers.RepeatedCompositeFieldContainer[VisitorPageView]
    invite_shown_at: _timestamp_pb2.Timestamp
    last_interaction_at: _timestamp_pb2.Timestamp
    open_case_id: str
    open_case_number: int
    region: str
    open_case_operator_id: str
    open_case_operator_name: str
    page_hidden: bool
    open_case_joined_operators: _containers.RepeatedCompositeFieldContainer[VisitorCaseOperator]
    email_verified: bool
    skip_triage_and_csat: bool
    skip_triage: bool
    skip_csat: bool
    def __init__(self, id: _Optional[str] = ..., external_id: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ..., phone: _Optional[str] = ..., person_id: _Optional[str] = ..., status: _Optional[_Union[VisitorStatus, str]] = ..., channel: _Optional[_Union[VisitorChannel, str]] = ..., current_page: _Optional[str] = ..., current_page_title: _Optional[str] = ..., referrer: _Optional[str] = ..., ip: _Optional[str] = ..., user_agent: _Optional[str] = ..., browser: _Optional[str] = ..., os: _Optional[str] = ..., device: _Optional[str] = ..., country: _Optional[str] = ..., city: _Optional[str] = ..., language: _Optional[str] = ..., timezone: _Optional[str] = ..., custom_data: _Optional[_Iterable[_Union[CustomDataField, _Mapping]]] = ..., custom_fields: _Optional[_Mapping[str, str]] = ..., visit_count: _Optional[int] = ..., page_views: _Optional[int] = ..., conversation_count: _Optional[int] = ..., unread_count: _Optional[int] = ..., first_seen_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_activity: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., tags: _Optional[_Iterable[str]] = ..., widget_config_id: _Optional[str] = ..., active_conversation_id: _Optional[str] = ..., company: _Optional[str] = ..., description: _Optional[str] = ..., basic_fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., channel_identities: _Optional[_Iterable[_Union[ChannelIdentity, _Mapping]]] = ..., merged_into_id: _Optional[str] = ..., merged_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., session_started_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., person_name: _Optional[str] = ..., avatar_url: _Optional[str] = ..., blocked: _Optional[bool] = ..., blocked_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., traffic_source: _Optional[_Union[VisitorTrafficSource, str]] = ..., traffic_source_name: _Optional[str] = ..., utm_source: _Optional[str] = ..., utm_medium: _Optional[str] = ..., utm_campaign: _Optional[str] = ..., landing_page: _Optional[str] = ..., session_pages: _Optional[_Iterable[_Union[VisitorPageView, _Mapping]]] = ..., invite_shown_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_interaction_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., open_case_id: _Optional[str] = ..., open_case_number: _Optional[int] = ..., region: _Optional[str] = ..., open_case_operator_id: _Optional[str] = ..., open_case_operator_name: _Optional[str] = ..., page_hidden: _Optional[bool] = ..., open_case_joined_operators: _Optional[_Iterable[_Union[VisitorCaseOperator, _Mapping]]] = ..., email_verified: _Optional[bool] = ..., skip_triage_and_csat: _Optional[bool] = ..., skip_triage: _Optional[bool] = ..., skip_csat: _Optional[bool] = ...) -> None: ...

class CreateVisitorRequest(_message.Message):
    __slots__ = ("visitor",)
    VISITOR_FIELD_NUMBER: _ClassVar[int]
    visitor: Visitor
    def __init__(self, visitor: _Optional[_Union[Visitor, _Mapping]] = ...) -> None: ...

class CreateVisitorResponse(_message.Message):
    __slots__ = ("visitor",)
    VISITOR_FIELD_NUMBER: _ClassVar[int]
    visitor: Visitor
    def __init__(self, visitor: _Optional[_Union[Visitor, _Mapping]] = ...) -> None: ...

class GetVisitorRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetVisitorResponse(_message.Message):
    __slots__ = ("visitor",)
    VISITOR_FIELD_NUMBER: _ClassVar[int]
    visitor: Visitor
    def __init__(self, visitor: _Optional[_Union[Visitor, _Mapping]] = ...) -> None: ...

class ListVisitorRequest(_message.Message):
    __slots__ = ("ids", "status", "channel", "search_term", "widget_config_id", "filter", "traffic_source")
    IDS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    SEARCH_TERM_FIELD_NUMBER: _ClassVar[int]
    WIDGET_CONFIG_ID_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    TRAFFIC_SOURCE_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    status: VisitorStatus
    channel: VisitorChannel
    search_term: str
    widget_config_id: str
    filter: _filter_pb2.Filter
    traffic_source: VisitorTrafficSource
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., status: _Optional[_Union[VisitorStatus, str]] = ..., channel: _Optional[_Union[VisitorChannel, str]] = ..., search_term: _Optional[str] = ..., widget_config_id: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., traffic_source: _Optional[_Union[VisitorTrafficSource, str]] = ...) -> None: ...

class VisitorWidgetCount(_message.Message):
    __slots__ = ("widget_config_id", "count")
    WIDGET_CONFIG_ID_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    widget_config_id: str
    count: int
    def __init__(self, widget_config_id: _Optional[str] = ..., count: _Optional[int] = ...) -> None: ...

class ListVisitorResponse(_message.Message):
    __slots__ = ("visitorList", "next_page_token", "total_count", "online_count", "widget_counts")
    VISITORLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    TOTAL_COUNT_FIELD_NUMBER: _ClassVar[int]
    ONLINE_COUNT_FIELD_NUMBER: _ClassVar[int]
    WIDGET_COUNTS_FIELD_NUMBER: _ClassVar[int]
    visitorList: _containers.RepeatedCompositeFieldContainer[Visitor]
    next_page_token: str
    total_count: int
    online_count: int
    widget_counts: _containers.RepeatedCompositeFieldContainer[VisitorWidgetCount]
    def __init__(self, visitorList: _Optional[_Iterable[_Union[Visitor, _Mapping]]] = ..., next_page_token: _Optional[str] = ..., total_count: _Optional[int] = ..., online_count: _Optional[int] = ..., widget_counts: _Optional[_Iterable[_Union[VisitorWidgetCount, _Mapping]]] = ...) -> None: ...

class UpdateVisitorRequest(_message.Message):
    __slots__ = ("id", "visitor", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    VISITOR_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    visitor: Visitor
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., visitor: _Optional[_Union[Visitor, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateVisitorResponse(_message.Message):
    __slots__ = ("visitor",)
    VISITOR_FIELD_NUMBER: _ClassVar[int]
    visitor: Visitor
    def __init__(self, visitor: _Optional[_Union[Visitor, _Mapping]] = ...) -> None: ...

class DeleteVisitorRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteVisitorResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class TrackVisitorRequest(_message.Message):
    __slots__ = ("visitor_id", "external_id", "widget_config_id", "current_page", "current_page_title", "referrer", "ip", "user_agent", "identity_email", "identity_token", "landing_page", "invite_shown", "idle_seconds", "city", "region", "country", "page_hidden", "visitor_key")
    VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    EXTERNAL_ID_FIELD_NUMBER: _ClassVar[int]
    WIDGET_CONFIG_ID_FIELD_NUMBER: _ClassVar[int]
    CURRENT_PAGE_FIELD_NUMBER: _ClassVar[int]
    CURRENT_PAGE_TITLE_FIELD_NUMBER: _ClassVar[int]
    REFERRER_FIELD_NUMBER: _ClassVar[int]
    IP_FIELD_NUMBER: _ClassVar[int]
    USER_AGENT_FIELD_NUMBER: _ClassVar[int]
    IDENTITY_EMAIL_FIELD_NUMBER: _ClassVar[int]
    IDENTITY_TOKEN_FIELD_NUMBER: _ClassVar[int]
    LANDING_PAGE_FIELD_NUMBER: _ClassVar[int]
    INVITE_SHOWN_FIELD_NUMBER: _ClassVar[int]
    IDLE_SECONDS_FIELD_NUMBER: _ClassVar[int]
    CITY_FIELD_NUMBER: _ClassVar[int]
    REGION_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_FIELD_NUMBER: _ClassVar[int]
    PAGE_HIDDEN_FIELD_NUMBER: _ClassVar[int]
    VISITOR_KEY_FIELD_NUMBER: _ClassVar[int]
    visitor_id: str
    external_id: str
    widget_config_id: str
    current_page: str
    current_page_title: str
    referrer: str
    ip: str
    user_agent: str
    identity_email: str
    identity_token: str
    landing_page: str
    invite_shown: bool
    idle_seconds: int
    city: str
    region: str
    country: str
    page_hidden: bool
    visitor_key: str
    def __init__(self, visitor_id: _Optional[str] = ..., external_id: _Optional[str] = ..., widget_config_id: _Optional[str] = ..., current_page: _Optional[str] = ..., current_page_title: _Optional[str] = ..., referrer: _Optional[str] = ..., ip: _Optional[str] = ..., user_agent: _Optional[str] = ..., identity_email: _Optional[str] = ..., identity_token: _Optional[str] = ..., landing_page: _Optional[str] = ..., invite_shown: _Optional[bool] = ..., idle_seconds: _Optional[int] = ..., city: _Optional[str] = ..., region: _Optional[str] = ..., country: _Optional[str] = ..., page_hidden: _Optional[bool] = ..., visitor_key: _Optional[str] = ...) -> None: ...

class TrackVisitorResponse(_message.Message):
    __slots__ = ("visitor", "is_new")
    VISITOR_FIELD_NUMBER: _ClassVar[int]
    IS_NEW_FIELD_NUMBER: _ClassVar[int]
    visitor: Visitor
    is_new: bool
    def __init__(self, visitor: _Optional[_Union[Visitor, _Mapping]] = ..., is_new: _Optional[bool] = ...) -> None: ...

class IdentifyVisitorRequest(_message.Message):
    __slots__ = ("visitor_id", "external_id", "name", "email", "phone", "company", "description", "custom_data", "visitor_key", "identity_token")
    VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    EXTERNAL_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    COMPANY_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_DATA_FIELD_NUMBER: _ClassVar[int]
    VISITOR_KEY_FIELD_NUMBER: _ClassVar[int]
    IDENTITY_TOKEN_FIELD_NUMBER: _ClassVar[int]
    visitor_id: str
    external_id: str
    name: str
    email: str
    phone: str
    company: str
    description: str
    custom_data: _containers.RepeatedCompositeFieldContainer[CustomDataField]
    visitor_key: str
    identity_token: str
    def __init__(self, visitor_id: _Optional[str] = ..., external_id: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ..., phone: _Optional[str] = ..., company: _Optional[str] = ..., description: _Optional[str] = ..., custom_data: _Optional[_Iterable[_Union[CustomDataField, _Mapping]]] = ..., visitor_key: _Optional[str] = ..., identity_token: _Optional[str] = ...) -> None: ...

class IdentifyVisitorResponse(_message.Message):
    __slots__ = ("visitor",)
    VISITOR_FIELD_NUMBER: _ClassVar[int]
    visitor: Visitor
    def __init__(self, visitor: _Optional[_Union[Visitor, _Mapping]] = ...) -> None: ...

class StartVisitorConversationRequest(_message.Message):
    __slots__ = ("visitor_id", "operator_id", "message", "department_id")
    VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_ID_FIELD_NUMBER: _ClassVar[int]
    visitor_id: str
    operator_id: str
    message: str
    department_id: str
    def __init__(self, visitor_id: _Optional[str] = ..., operator_id: _Optional[str] = ..., message: _Optional[str] = ..., department_id: _Optional[str] = ...) -> None: ...

class StartVisitorConversationResponse(_message.Message):
    __slots__ = ("conversation_id", "visitor")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    VISITOR_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    visitor: Visitor
    def __init__(self, conversation_id: _Optional[str] = ..., visitor: _Optional[_Union[Visitor, _Mapping]] = ...) -> None: ...

class AddChannelIdentityRequest(_message.Message):
    __slots__ = ("visitor_id", "identity")
    VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    IDENTITY_FIELD_NUMBER: _ClassVar[int]
    visitor_id: str
    identity: ChannelIdentity
    def __init__(self, visitor_id: _Optional[str] = ..., identity: _Optional[_Union[ChannelIdentity, _Mapping]] = ...) -> None: ...

class AddChannelIdentityResponse(_message.Message):
    __slots__ = ("visitor",)
    VISITOR_FIELD_NUMBER: _ClassVar[int]
    visitor: Visitor
    def __init__(self, visitor: _Optional[_Union[Visitor, _Mapping]] = ...) -> None: ...

class SuggestMergesRequest(_message.Message):
    __slots__ = ("visitor_id", "max_results")
    VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    MAX_RESULTS_FIELD_NUMBER: _ClassVar[int]
    visitor_id: str
    max_results: int
    def __init__(self, visitor_id: _Optional[str] = ..., max_results: _Optional[int] = ...) -> None: ...

class SuggestMergesResponse(_message.Message):
    __slots__ = ("suggestions",)
    SUGGESTIONS_FIELD_NUMBER: _ClassVar[int]
    suggestions: _containers.RepeatedCompositeFieldContainer[MergeSuggestion]
    def __init__(self, suggestions: _Optional[_Iterable[_Union[MergeSuggestion, _Mapping]]] = ...) -> None: ...

class MergeVisitorRequest(_message.Message):
    __slots__ = ("target_id", "source_id", "acknowledged_signals")
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    ACKNOWLEDGED_SIGNALS_FIELD_NUMBER: _ClassVar[int]
    target_id: str
    source_id: str
    acknowledged_signals: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, target_id: _Optional[str] = ..., source_id: _Optional[str] = ..., acknowledged_signals: _Optional[_Iterable[str]] = ...) -> None: ...

class MergeVisitorResponse(_message.Message):
    __slots__ = ("audit_id", "cases_migrated_count", "revert_window_until")
    AUDIT_ID_FIELD_NUMBER: _ClassVar[int]
    CASES_MIGRATED_COUNT_FIELD_NUMBER: _ClassVar[int]
    REVERT_WINDOW_UNTIL_FIELD_NUMBER: _ClassVar[int]
    audit_id: str
    cases_migrated_count: int
    revert_window_until: _timestamp_pb2.Timestamp
    def __init__(self, audit_id: _Optional[str] = ..., cases_migrated_count: _Optional[int] = ..., revert_window_until: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class RevertVisitorMergeRequest(_message.Message):
    __slots__ = ("audit_id", "reason")
    AUDIT_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    audit_id: str
    reason: str
    def __init__(self, audit_id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class RevertVisitorMergeResponse(_message.Message):
    __slots__ = ("success",)
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    success: bool
    def __init__(self, success: _Optional[bool] = ...) -> None: ...

class ListVisitorMergeAuditRequest(_message.Message):
    __slots__ = ("filter", "target_visitor_id", "source_visitor_id")
    FILTER_FIELD_NUMBER: _ClassVar[int]
    TARGET_VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    filter: _filter_pb2.Filter
    target_visitor_id: str
    source_visitor_id: str
    def __init__(self, filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., target_visitor_id: _Optional[str] = ..., source_visitor_id: _Optional[str] = ...) -> None: ...

class ListVisitorMergeAuditResponse(_message.Message):
    __slots__ = ("visitorMergeAuditList", "next_page_token", "total_count")
    VISITORMERGEAUDITLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    TOTAL_COUNT_FIELD_NUMBER: _ClassVar[int]
    visitorMergeAuditList: _containers.RepeatedCompositeFieldContainer[VisitorMergeAudit]
    next_page_token: str
    total_count: int
    def __init__(self, visitorMergeAuditList: _Optional[_Iterable[_Union[VisitorMergeAudit, _Mapping]]] = ..., next_page_token: _Optional[str] = ..., total_count: _Optional[int] = ...) -> None: ...

class GetVisitorMergeAuditRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetVisitorMergeAuditResponse(_message.Message):
    __slots__ = ("visitorMergeAudit",)
    VISITORMERGEAUDIT_FIELD_NUMBER: _ClassVar[int]
    visitorMergeAudit: VisitorMergeAudit
    def __init__(self, visitorMergeAudit: _Optional[_Union[VisitorMergeAudit, _Mapping]] = ...) -> None: ...

class VisitorStatsRequest(_message.Message):
    __slots__ = ("to",)
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    to: _timestamp_pb2.Timestamp
    def __init__(self, to: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., **kwargs) -> None: ...

class VisitorStatsGroup(_message.Message):
    __slots__ = ("key", "label", "visits", "visitors", "new_visitors", "peak_online", "peak_online_at")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    VISITS_FIELD_NUMBER: _ClassVar[int]
    VISITORS_FIELD_NUMBER: _ClassVar[int]
    NEW_VISITORS_FIELD_NUMBER: _ClassVar[int]
    PEAK_ONLINE_FIELD_NUMBER: _ClassVar[int]
    PEAK_ONLINE_AT_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    visits: int
    visitors: int
    new_visitors: int
    peak_online: int
    peak_online_at: _timestamp_pb2.Timestamp
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., visits: _Optional[int] = ..., visitors: _Optional[int] = ..., new_visitors: _Optional[int] = ..., peak_online: _Optional[int] = ..., peak_online_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class VisitorStatsRecords(_message.Message):
    __slots__ = ("best_day", "best_day_visitors", "best_day_visits", "peak_online", "peak_online_at", "since")
    BEST_DAY_FIELD_NUMBER: _ClassVar[int]
    BEST_DAY_VISITORS_FIELD_NUMBER: _ClassVar[int]
    BEST_DAY_VISITS_FIELD_NUMBER: _ClassVar[int]
    PEAK_ONLINE_FIELD_NUMBER: _ClassVar[int]
    PEAK_ONLINE_AT_FIELD_NUMBER: _ClassVar[int]
    SINCE_FIELD_NUMBER: _ClassVar[int]
    best_day: str
    best_day_visitors: int
    best_day_visits: int
    peak_online: int
    peak_online_at: _timestamp_pb2.Timestamp
    since: _timestamp_pb2.Timestamp
    def __init__(self, best_day: _Optional[str] = ..., best_day_visitors: _Optional[int] = ..., best_day_visits: _Optional[int] = ..., peak_online: _Optional[int] = ..., peak_online_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., since: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class VisitorStatsResponse(_message.Message):
    __slots__ = ("totals", "days", "hours", "connections", "records")
    TOTALS_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    HOURS_FIELD_NUMBER: _ClassVar[int]
    CONNECTIONS_FIELD_NUMBER: _ClassVar[int]
    RECORDS_FIELD_NUMBER: _ClassVar[int]
    totals: VisitorStatsGroup
    days: _containers.RepeatedCompositeFieldContainer[VisitorStatsGroup]
    hours: _containers.RepeatedCompositeFieldContainer[VisitorStatsGroup]
    connections: _containers.RepeatedCompositeFieldContainer[VisitorStatsGroup]
    records: VisitorStatsRecords
    def __init__(self, totals: _Optional[_Union[VisitorStatsGroup, _Mapping]] = ..., days: _Optional[_Iterable[_Union[VisitorStatsGroup, _Mapping]]] = ..., hours: _Optional[_Iterable[_Union[VisitorStatsGroup, _Mapping]]] = ..., connections: _Optional[_Iterable[_Union[VisitorStatsGroup, _Mapping]]] = ..., records: _Optional[_Union[VisitorStatsRecords, _Mapping]] = ...) -> None: ...

class VisitorPresenceRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class VisitorPresenceResponse(_message.Message):
    __slots__ = ("visitors",)
    VISITORS_FIELD_NUMBER: _ClassVar[int]
    visitors: _containers.RepeatedCompositeFieldContainer[VisitorConnections]
    def __init__(self, visitors: _Optional[_Iterable[_Union[VisitorConnections, _Mapping]]] = ...) -> None: ...

class VisitorConnections(_message.Message):
    __slots__ = ("visitor_id", "connections")
    VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    CONNECTIONS_FIELD_NUMBER: _ClassVar[int]
    visitor_id: str
    connections: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, visitor_id: _Optional[str] = ..., connections: _Optional[_Iterable[str]] = ...) -> None: ...
