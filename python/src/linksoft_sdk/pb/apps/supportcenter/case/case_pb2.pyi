import datetime

from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from linksoft_sdk.pb.apps.message import message_pb2 as _message_pb2
from linksoft_sdk.pb.apps.supportcenter.case import interaction_pb2 as _interaction_pb2
from linksoft_sdk.pb.apps.supportcenter.visitor import visitor_pb2 as _visitor_pb2
from linksoft_sdk.pb.apps.ai.agent.lesson import lesson_pb2 as _lesson_pb2
from linksoft_sdk.pb.exports import exports_pb2 as _exports_pb2
from linksoft_sdk.pb.apps.report import report_pb2 as _report_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AiSuggestionUse(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AI_SUGGESTION_USE_UNSPECIFIED: _ClassVar[AiSuggestionUse]
    AI_SUGGESTION_USE_FULL: _ClassVar[AiSuggestionUse]
    AI_SUGGESTION_USE_EDITED: _ClassVar[AiSuggestionUse]

class CaseStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CASE_STATUS_UNSPECIFIED: _ClassVar[CaseStatus]
    CASE_STATUS_WAITING: _ClassVar[CaseStatus]
    CASE_STATUS_IN_PROGRESS: _ClassVar[CaseStatus]
    CASE_STATUS_RESOLVED: _ClassVar[CaseStatus]
    CASE_STATUS_CLOSED: _ClassVar[CaseStatus]

class CaseQueue(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CASE_QUEUE_UNSPECIFIED: _ClassVar[CaseQueue]
    CASE_QUEUE_TEAM: _ClassVar[CaseQueue]
    CASE_QUEUE_AI: _ClassVar[CaseQueue]
    CASE_QUEUE_TRIAGE: _ClassVar[CaseQueue]

class CallKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CALL_KIND_UNSPECIFIED: _ClassVar[CallKind]
    CALL_KIND_VIDEO: _ClassVar[CallKind]
    CALL_KIND_AUDIO: _ClassVar[CallKind]

class PhoneCallApp(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PHONE_CALL_APP_UNSPECIFIED: _ClassVar[PhoneCallApp]
    PHONE_CALL_APP_PHONE: _ClassVar[PhoneCallApp]
    PHONE_CALL_APP_SOFTPHONE: _ClassVar[PhoneCallApp]
    PHONE_CALL_APP_CALLTO: _ClassVar[PhoneCallApp]
    PHONE_CALL_APP_WHATSAPP: _ClassVar[PhoneCallApp]
AI_SUGGESTION_USE_UNSPECIFIED: AiSuggestionUse
AI_SUGGESTION_USE_FULL: AiSuggestionUse
AI_SUGGESTION_USE_EDITED: AiSuggestionUse
CASE_STATUS_UNSPECIFIED: CaseStatus
CASE_STATUS_WAITING: CaseStatus
CASE_STATUS_IN_PROGRESS: CaseStatus
CASE_STATUS_RESOLVED: CaseStatus
CASE_STATUS_CLOSED: CaseStatus
CASE_QUEUE_UNSPECIFIED: CaseQueue
CASE_QUEUE_TEAM: CaseQueue
CASE_QUEUE_AI: CaseQueue
CASE_QUEUE_TRIAGE: CaseQueue
CALL_KIND_UNSPECIFIED: CallKind
CALL_KIND_VIDEO: CallKind
CALL_KIND_AUDIO: CallKind
PHONE_CALL_APP_UNSPECIFIED: PhoneCallApp
PHONE_CALL_APP_PHONE: PhoneCallApp
PHONE_CALL_APP_SOFTPHONE: PhoneCallApp
PHONE_CALL_APP_CALLTO: PhoneCallApp
PHONE_CALL_APP_WHATSAPP: PhoneCallApp

class VisitorMetadata(_message.Message):
    __slots__ = ("ip", "user_agent", "current_page", "referrer", "country", "city", "browser", "os", "device", "language")
    IP_FIELD_NUMBER: _ClassVar[int]
    USER_AGENT_FIELD_NUMBER: _ClassVar[int]
    CURRENT_PAGE_FIELD_NUMBER: _ClassVar[int]
    REFERRER_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_FIELD_NUMBER: _ClassVar[int]
    CITY_FIELD_NUMBER: _ClassVar[int]
    BROWSER_FIELD_NUMBER: _ClassVar[int]
    OS_FIELD_NUMBER: _ClassVar[int]
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    ip: str
    user_agent: str
    current_page: str
    referrer: str
    country: str
    city: str
    browser: str
    os: str
    device: str
    language: str
    def __init__(self, ip: _Optional[str] = ..., user_agent: _Optional[str] = ..., current_page: _Optional[str] = ..., referrer: _Optional[str] = ..., country: _Optional[str] = ..., city: _Optional[str] = ..., browser: _Optional[str] = ..., os: _Optional[str] = ..., device: _Optional[str] = ..., language: _Optional[str] = ...) -> None: ...

class Case(_message.Message):
    __slots__ = ("id", "visitor_id", "visitor_name", "visitor_email", "visitor_company", "visitor_phone", "person_id", "operator_id", "operator_name", "department_id", "department_name", "status", "channel_origin", "priority", "tags", "custom_fields", "visitor_metadata", "unread_count", "interaction_count", "created_at", "updated_at", "resolved_at", "last_message_at", "unanswered_alert_at", "csat_requested_at", "csat_skipped", "closed_at", "last_message_preview", "last_message_channel", "last_message_interaction_id", "last_message_delivery_status", "widget_config_id", "bot_active", "triage_mode", "triage_summary_id", "bot_message_count", "bot_tokens_used", "bot_agent_id", "bot_agent_name", "merged_into_case_id", "merged_at", "participant_ids", "integration_id", "channel_id", "title", "csat_rating", "csat_comment", "csat_responded_at", "first_response_at", "queued_at", "ring_operator_id", "ring_expires_at", "assigned_at", "last_ring_operator_id", "pending_operator_id", "executed_automation_ids", "declined_operator_ids", "spam", "suspect", "suspect_reason", "number", "import_key", "joined_operators", "rescue_at", "rescuing", "linked_cases", "dismissed_suggestion_ids", "channels", "offline_notified_at", "transcript_sent_at", "ai_suggestion", "ai_suggestion_off", "inactivity_warned_at", "origin", "title_by_ai", "automation_follow_up", "pending_department_id", "protocol", "reopen_count", "bot_handoff_at", "automation_agent_id", "ai_lessons_at", "basic_fields", "visitor_email_verified", "visitor_avatar_url", "visitor_blocked")
    class CustomFieldsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    VISITOR_NAME_FIELD_NUMBER: _ClassVar[int]
    VISITOR_EMAIL_FIELD_NUMBER: _ClassVar[int]
    VISITOR_COMPANY_FIELD_NUMBER: _ClassVar[int]
    VISITOR_PHONE_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_NAME_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_ID_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_NAME_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ORIGIN_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_FIELDS_FIELD_NUMBER: _ClassVar[int]
    VISITOR_METADATA_FIELD_NUMBER: _ClassVar[int]
    UNREAD_COUNT_FIELD_NUMBER: _ClassVar[int]
    INTERACTION_COUNT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    RESOLVED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_AT_FIELD_NUMBER: _ClassVar[int]
    UNANSWERED_ALERT_AT_FIELD_NUMBER: _ClassVar[int]
    CSAT_REQUESTED_AT_FIELD_NUMBER: _ClassVar[int]
    CSAT_SKIPPED_FIELD_NUMBER: _ClassVar[int]
    CLOSED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_PREVIEW_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_CHANNEL_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_INTERACTION_ID_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_DELIVERY_STATUS_FIELD_NUMBER: _ClassVar[int]
    WIDGET_CONFIG_ID_FIELD_NUMBER: _ClassVar[int]
    BOT_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    TRIAGE_MODE_FIELD_NUMBER: _ClassVar[int]
    TRIAGE_SUMMARY_ID_FIELD_NUMBER: _ClassVar[int]
    BOT_MESSAGE_COUNT_FIELD_NUMBER: _ClassVar[int]
    BOT_TOKENS_USED_FIELD_NUMBER: _ClassVar[int]
    BOT_AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    BOT_AGENT_NAME_FIELD_NUMBER: _ClassVar[int]
    MERGED_INTO_CASE_ID_FIELD_NUMBER: _ClassVar[int]
    MERGED_AT_FIELD_NUMBER: _ClassVar[int]
    PARTICIPANT_IDS_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    CSAT_RATING_FIELD_NUMBER: _ClassVar[int]
    CSAT_COMMENT_FIELD_NUMBER: _ClassVar[int]
    CSAT_RESPONDED_AT_FIELD_NUMBER: _ClassVar[int]
    FIRST_RESPONSE_AT_FIELD_NUMBER: _ClassVar[int]
    QUEUED_AT_FIELD_NUMBER: _ClassVar[int]
    RING_OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    RING_EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    ASSIGNED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_RING_OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    PENDING_OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    EXECUTED_AUTOMATION_IDS_FIELD_NUMBER: _ClassVar[int]
    DECLINED_OPERATOR_IDS_FIELD_NUMBER: _ClassVar[int]
    SPAM_FIELD_NUMBER: _ClassVar[int]
    SUSPECT_FIELD_NUMBER: _ClassVar[int]
    SUSPECT_REASON_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    IMPORT_KEY_FIELD_NUMBER: _ClassVar[int]
    JOINED_OPERATORS_FIELD_NUMBER: _ClassVar[int]
    RESCUE_AT_FIELD_NUMBER: _ClassVar[int]
    RESCUING_FIELD_NUMBER: _ClassVar[int]
    LINKED_CASES_FIELD_NUMBER: _ClassVar[int]
    DISMISSED_SUGGESTION_IDS_FIELD_NUMBER: _ClassVar[int]
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    OFFLINE_NOTIFIED_AT_FIELD_NUMBER: _ClassVar[int]
    TRANSCRIPT_SENT_AT_FIELD_NUMBER: _ClassVar[int]
    AI_SUGGESTION_FIELD_NUMBER: _ClassVar[int]
    AI_SUGGESTION_OFF_FIELD_NUMBER: _ClassVar[int]
    INACTIVITY_WARNED_AT_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    TITLE_BY_AI_FIELD_NUMBER: _ClassVar[int]
    AUTOMATION_FOLLOW_UP_FIELD_NUMBER: _ClassVar[int]
    PENDING_DEPARTMENT_ID_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_FIELD_NUMBER: _ClassVar[int]
    REOPEN_COUNT_FIELD_NUMBER: _ClassVar[int]
    BOT_HANDOFF_AT_FIELD_NUMBER: _ClassVar[int]
    AUTOMATION_AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    AI_LESSONS_AT_FIELD_NUMBER: _ClassVar[int]
    BASIC_FIELDS_FIELD_NUMBER: _ClassVar[int]
    VISITOR_EMAIL_VERIFIED_FIELD_NUMBER: _ClassVar[int]
    VISITOR_AVATAR_URL_FIELD_NUMBER: _ClassVar[int]
    VISITOR_BLOCKED_FIELD_NUMBER: _ClassVar[int]
    id: str
    visitor_id: str
    visitor_name: str
    visitor_email: str
    visitor_company: str
    visitor_phone: str
    person_id: str
    operator_id: str
    operator_name: str
    department_id: str
    department_name: str
    status: CaseStatus
    channel_origin: _message_pb2.Channel
    priority: _message_pb2.Priority
    tags: _containers.RepeatedScalarFieldContainer[str]
    custom_fields: _containers.ScalarMap[str, str]
    visitor_metadata: VisitorMetadata
    unread_count: int
    interaction_count: int
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    resolved_at: _timestamp_pb2.Timestamp
    last_message_at: _timestamp_pb2.Timestamp
    unanswered_alert_at: _timestamp_pb2.Timestamp
    csat_requested_at: _timestamp_pb2.Timestamp
    csat_skipped: bool
    closed_at: _timestamp_pb2.Timestamp
    last_message_preview: str
    last_message_channel: _message_pb2.Channel
    last_message_interaction_id: str
    last_message_delivery_status: str
    widget_config_id: str
    bot_active: bool
    triage_mode: bool
    triage_summary_id: str
    bot_message_count: int
    bot_tokens_used: int
    bot_agent_id: str
    bot_agent_name: str
    merged_into_case_id: str
    merged_at: _timestamp_pb2.Timestamp
    participant_ids: _containers.RepeatedScalarFieldContainer[str]
    integration_id: str
    channel_id: str
    title: str
    csat_rating: int
    csat_comment: str
    csat_responded_at: _timestamp_pb2.Timestamp
    first_response_at: _timestamp_pb2.Timestamp
    queued_at: _timestamp_pb2.Timestamp
    ring_operator_id: str
    ring_expires_at: _timestamp_pb2.Timestamp
    assigned_at: _timestamp_pb2.Timestamp
    last_ring_operator_id: str
    pending_operator_id: str
    executed_automation_ids: _containers.RepeatedScalarFieldContainer[str]
    declined_operator_ids: _containers.RepeatedScalarFieldContainer[str]
    spam: bool
    suspect: bool
    suspect_reason: str
    number: int
    import_key: str
    joined_operators: _containers.RepeatedCompositeFieldContainer[CaseOperatorRef]
    rescue_at: _timestamp_pb2.Timestamp
    rescuing: bool
    linked_cases: _containers.RepeatedCompositeFieldContainer[CaseLinkRef]
    dismissed_suggestion_ids: _containers.RepeatedScalarFieldContainer[str]
    channels: _containers.RepeatedScalarFieldContainer[_message_pb2.Channel]
    offline_notified_at: _timestamp_pb2.Timestamp
    transcript_sent_at: _timestamp_pb2.Timestamp
    ai_suggestion: CaseAiSuggestion
    ai_suggestion_off: bool
    inactivity_warned_at: _timestamp_pb2.Timestamp
    origin: _containers.RepeatedCompositeFieldContainer[_visitor_pb2.CustomDataField]
    title_by_ai: bool
    automation_follow_up: AutomationFollowUp
    pending_department_id: str
    protocol: str
    reopen_count: int
    bot_handoff_at: _timestamp_pb2.Timestamp
    automation_agent_id: str
    ai_lessons_at: _timestamp_pb2.Timestamp
    basic_fields: _metadata_pb2.BasicFields
    visitor_email_verified: bool
    visitor_avatar_url: str
    visitor_blocked: bool
    def __init__(self, id: _Optional[str] = ..., visitor_id: _Optional[str] = ..., visitor_name: _Optional[str] = ..., visitor_email: _Optional[str] = ..., visitor_company: _Optional[str] = ..., visitor_phone: _Optional[str] = ..., person_id: _Optional[str] = ..., operator_id: _Optional[str] = ..., operator_name: _Optional[str] = ..., department_id: _Optional[str] = ..., department_name: _Optional[str] = ..., status: _Optional[_Union[CaseStatus, str]] = ..., channel_origin: _Optional[_Union[_message_pb2.Channel, str]] = ..., priority: _Optional[_Union[_message_pb2.Priority, str]] = ..., tags: _Optional[_Iterable[str]] = ..., custom_fields: _Optional[_Mapping[str, str]] = ..., visitor_metadata: _Optional[_Union[VisitorMetadata, _Mapping]] = ..., unread_count: _Optional[int] = ..., interaction_count: _Optional[int] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., resolved_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_message_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., unanswered_alert_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., csat_requested_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., csat_skipped: _Optional[bool] = ..., closed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_message_preview: _Optional[str] = ..., last_message_channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., last_message_interaction_id: _Optional[str] = ..., last_message_delivery_status: _Optional[str] = ..., widget_config_id: _Optional[str] = ..., bot_active: _Optional[bool] = ..., triage_mode: _Optional[bool] = ..., triage_summary_id: _Optional[str] = ..., bot_message_count: _Optional[int] = ..., bot_tokens_used: _Optional[int] = ..., bot_agent_id: _Optional[str] = ..., bot_agent_name: _Optional[str] = ..., merged_into_case_id: _Optional[str] = ..., merged_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., participant_ids: _Optional[_Iterable[str]] = ..., integration_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., csat_rating: _Optional[int] = ..., csat_comment: _Optional[str] = ..., csat_responded_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., first_response_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., queued_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., ring_operator_id: _Optional[str] = ..., ring_expires_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., assigned_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_ring_operator_id: _Optional[str] = ..., pending_operator_id: _Optional[str] = ..., executed_automation_ids: _Optional[_Iterable[str]] = ..., declined_operator_ids: _Optional[_Iterable[str]] = ..., spam: _Optional[bool] = ..., suspect: _Optional[bool] = ..., suspect_reason: _Optional[str] = ..., number: _Optional[int] = ..., import_key: _Optional[str] = ..., joined_operators: _Optional[_Iterable[_Union[CaseOperatorRef, _Mapping]]] = ..., rescue_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., rescuing: _Optional[bool] = ..., linked_cases: _Optional[_Iterable[_Union[CaseLinkRef, _Mapping]]] = ..., dismissed_suggestion_ids: _Optional[_Iterable[str]] = ..., channels: _Optional[_Iterable[_Union[_message_pb2.Channel, str]]] = ..., offline_notified_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., transcript_sent_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., ai_suggestion: _Optional[_Union[CaseAiSuggestion, _Mapping]] = ..., ai_suggestion_off: _Optional[bool] = ..., inactivity_warned_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., origin: _Optional[_Iterable[_Union[_visitor_pb2.CustomDataField, _Mapping]]] = ..., title_by_ai: _Optional[bool] = ..., automation_follow_up: _Optional[_Union[AutomationFollowUp, _Mapping]] = ..., pending_department_id: _Optional[str] = ..., protocol: _Optional[str] = ..., reopen_count: _Optional[int] = ..., bot_handoff_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., automation_agent_id: _Optional[str] = ..., ai_lessons_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., basic_fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., visitor_email_verified: _Optional[bool] = ..., visitor_avatar_url: _Optional[str] = ..., visitor_blocked: _Optional[bool] = ...) -> None: ...

class AutomationFollowUp(_message.Message):
    __slots__ = ("rule_id", "since")
    RULE_ID_FIELD_NUMBER: _ClassVar[int]
    SINCE_FIELD_NUMBER: _ClassVar[int]
    rule_id: str
    since: _timestamp_pb2.Timestamp
    def __init__(self, rule_id: _Optional[str] = ..., since: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CaseLinkRef(_message.Message):
    __slots__ = ("id", "number", "channel_origin")
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ORIGIN_FIELD_NUMBER: _ClassVar[int]
    id: str
    number: int
    channel_origin: _message_pb2.Channel
    def __init__(self, id: _Optional[str] = ..., number: _Optional[int] = ..., channel_origin: _Optional[_Union[_message_pb2.Channel, str]] = ...) -> None: ...

class CaseDashboardRequest(_message.Message):
    __slots__ = ("to", "department_id", "operator_id")
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_ID_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    to: _timestamp_pb2.Timestamp
    department_id: str
    operator_id: str
    def __init__(self, to: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., department_id: _Optional[str] = ..., operator_id: _Optional[str] = ..., **kwargs) -> None: ...

class CaseDashboardResponse(_message.Message):
    __slots__ = ("totals", "operators", "channels", "period", "top_visitors", "rating_distribution", "bot", "backlog", "connections", "previous_totals", "departments", "period_by_department", "period_by_channel", "peak_hours", "topics", "untagged_cases", "quality", "oldest_open")
    TOTALS_FIELD_NUMBER: _ClassVar[int]
    OPERATORS_FIELD_NUMBER: _ClassVar[int]
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    PERIOD_FIELD_NUMBER: _ClassVar[int]
    TOP_VISITORS_FIELD_NUMBER: _ClassVar[int]
    RATING_DISTRIBUTION_FIELD_NUMBER: _ClassVar[int]
    BOT_FIELD_NUMBER: _ClassVar[int]
    BACKLOG_FIELD_NUMBER: _ClassVar[int]
    CONNECTIONS_FIELD_NUMBER: _ClassVar[int]
    PREVIOUS_TOTALS_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENTS_FIELD_NUMBER: _ClassVar[int]
    PERIOD_BY_DEPARTMENT_FIELD_NUMBER: _ClassVar[int]
    PERIOD_BY_CHANNEL_FIELD_NUMBER: _ClassVar[int]
    PEAK_HOURS_FIELD_NUMBER: _ClassVar[int]
    TOPICS_FIELD_NUMBER: _ClassVar[int]
    UNTAGGED_CASES_FIELD_NUMBER: _ClassVar[int]
    QUALITY_FIELD_NUMBER: _ClassVar[int]
    OLDEST_OPEN_FIELD_NUMBER: _ClassVar[int]
    totals: CaseDashboardTotals
    operators: _containers.RepeatedCompositeFieldContainer[CaseOperatorMetrics]
    channels: _containers.RepeatedCompositeFieldContainer[CaseChannelCount]
    period: _containers.RepeatedCompositeFieldContainer[CasePeriodCount]
    top_visitors: _containers.RepeatedCompositeFieldContainer[CaseTopVisitor]
    rating_distribution: _containers.RepeatedCompositeFieldContainer[CaseRatingCount]
    bot: CaseBotUsage
    backlog: _containers.RepeatedCompositeFieldContainer[CaseBacklogAge]
    connections: _containers.RepeatedCompositeFieldContainer[CaseConnectionCount]
    previous_totals: CaseDashboardTotals
    departments: _containers.RepeatedCompositeFieldContainer[CaseDepartmentMetrics]
    period_by_department: _containers.RepeatedCompositeFieldContainer[CasePeriodGroupCount]
    period_by_channel: _containers.RepeatedCompositeFieldContainer[CasePeriodGroupCount]
    peak_hours: _containers.RepeatedCompositeFieldContainer[CaseHourCount]
    topics: _containers.RepeatedCompositeFieldContainer[CaseTopicCount]
    untagged_cases: int
    quality: CaseQualityMetrics
    oldest_open: CaseOldestOpen
    def __init__(self, totals: _Optional[_Union[CaseDashboardTotals, _Mapping]] = ..., operators: _Optional[_Iterable[_Union[CaseOperatorMetrics, _Mapping]]] = ..., channels: _Optional[_Iterable[_Union[CaseChannelCount, _Mapping]]] = ..., period: _Optional[_Iterable[_Union[CasePeriodCount, _Mapping]]] = ..., top_visitors: _Optional[_Iterable[_Union[CaseTopVisitor, _Mapping]]] = ..., rating_distribution: _Optional[_Iterable[_Union[CaseRatingCount, _Mapping]]] = ..., bot: _Optional[_Union[CaseBotUsage, _Mapping]] = ..., backlog: _Optional[_Iterable[_Union[CaseBacklogAge, _Mapping]]] = ..., connections: _Optional[_Iterable[_Union[CaseConnectionCount, _Mapping]]] = ..., previous_totals: _Optional[_Union[CaseDashboardTotals, _Mapping]] = ..., departments: _Optional[_Iterable[_Union[CaseDepartmentMetrics, _Mapping]]] = ..., period_by_department: _Optional[_Iterable[_Union[CasePeriodGroupCount, _Mapping]]] = ..., period_by_channel: _Optional[_Iterable[_Union[CasePeriodGroupCount, _Mapping]]] = ..., peak_hours: _Optional[_Iterable[_Union[CaseHourCount, _Mapping]]] = ..., topics: _Optional[_Iterable[_Union[CaseTopicCount, _Mapping]]] = ..., untagged_cases: _Optional[int] = ..., quality: _Optional[_Union[CaseQualityMetrics, _Mapping]] = ..., oldest_open: _Optional[_Union[CaseOldestOpen, _Mapping]] = ...) -> None: ...

class CaseDashboardTotals(_message.Message):
    __slots__ = ("total_cases", "open_cases", "resolved_cases", "avg_resolution_minutes", "avg_first_response_minutes", "avg_rating", "rating_count")
    TOTAL_CASES_FIELD_NUMBER: _ClassVar[int]
    OPEN_CASES_FIELD_NUMBER: _ClassVar[int]
    RESOLVED_CASES_FIELD_NUMBER: _ClassVar[int]
    AVG_RESOLUTION_MINUTES_FIELD_NUMBER: _ClassVar[int]
    AVG_FIRST_RESPONSE_MINUTES_FIELD_NUMBER: _ClassVar[int]
    AVG_RATING_FIELD_NUMBER: _ClassVar[int]
    RATING_COUNT_FIELD_NUMBER: _ClassVar[int]
    total_cases: int
    open_cases: int
    resolved_cases: int
    avg_resolution_minutes: float
    avg_first_response_minutes: float
    avg_rating: float
    rating_count: int
    def __init__(self, total_cases: _Optional[int] = ..., open_cases: _Optional[int] = ..., resolved_cases: _Optional[int] = ..., avg_resolution_minutes: _Optional[float] = ..., avg_first_response_minutes: _Optional[float] = ..., avg_rating: _Optional[float] = ..., rating_count: _Optional[int] = ...) -> None: ...

class CaseOperatorMetrics(_message.Message):
    __slots__ = ("operator_id", "operator_name", "cases", "avg_resolution_minutes", "avg_first_response_minutes", "avg_rating", "department_names", "open_cases")
    OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_NAME_FIELD_NUMBER: _ClassVar[int]
    CASES_FIELD_NUMBER: _ClassVar[int]
    AVG_RESOLUTION_MINUTES_FIELD_NUMBER: _ClassVar[int]
    AVG_FIRST_RESPONSE_MINUTES_FIELD_NUMBER: _ClassVar[int]
    AVG_RATING_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_NAMES_FIELD_NUMBER: _ClassVar[int]
    OPEN_CASES_FIELD_NUMBER: _ClassVar[int]
    operator_id: str
    operator_name: str
    cases: int
    avg_resolution_minutes: float
    avg_first_response_minutes: float
    avg_rating: float
    department_names: _containers.RepeatedScalarFieldContainer[str]
    open_cases: int
    def __init__(self, operator_id: _Optional[str] = ..., operator_name: _Optional[str] = ..., cases: _Optional[int] = ..., avg_resolution_minutes: _Optional[float] = ..., avg_first_response_minutes: _Optional[float] = ..., avg_rating: _Optional[float] = ..., department_names: _Optional[_Iterable[str]] = ..., open_cases: _Optional[int] = ...) -> None: ...

class CaseDepartmentMetrics(_message.Message):
    __slots__ = ("department_id", "department_name", "cases", "open_cases", "resolved_cases", "avg_resolution_minutes", "avg_first_response_minutes", "avg_rating", "rating_count", "within_sla", "sla_measured", "previous_cases")
    DEPARTMENT_ID_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_NAME_FIELD_NUMBER: _ClassVar[int]
    CASES_FIELD_NUMBER: _ClassVar[int]
    OPEN_CASES_FIELD_NUMBER: _ClassVar[int]
    RESOLVED_CASES_FIELD_NUMBER: _ClassVar[int]
    AVG_RESOLUTION_MINUTES_FIELD_NUMBER: _ClassVar[int]
    AVG_FIRST_RESPONSE_MINUTES_FIELD_NUMBER: _ClassVar[int]
    AVG_RATING_FIELD_NUMBER: _ClassVar[int]
    RATING_COUNT_FIELD_NUMBER: _ClassVar[int]
    WITHIN_SLA_FIELD_NUMBER: _ClassVar[int]
    SLA_MEASURED_FIELD_NUMBER: _ClassVar[int]
    PREVIOUS_CASES_FIELD_NUMBER: _ClassVar[int]
    department_id: str
    department_name: str
    cases: int
    open_cases: int
    resolved_cases: int
    avg_resolution_minutes: float
    avg_first_response_minutes: float
    avg_rating: float
    rating_count: int
    within_sla: int
    sla_measured: int
    previous_cases: int
    def __init__(self, department_id: _Optional[str] = ..., department_name: _Optional[str] = ..., cases: _Optional[int] = ..., open_cases: _Optional[int] = ..., resolved_cases: _Optional[int] = ..., avg_resolution_minutes: _Optional[float] = ..., avg_first_response_minutes: _Optional[float] = ..., avg_rating: _Optional[float] = ..., rating_count: _Optional[int] = ..., within_sla: _Optional[int] = ..., sla_measured: _Optional[int] = ..., previous_cases: _Optional[int] = ...) -> None: ...

class CasePeriodGroupCount(_message.Message):
    __slots__ = ("day", "key", "label", "count")
    DAY_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    day: str
    key: str
    label: str
    count: int
    def __init__(self, day: _Optional[str] = ..., key: _Optional[str] = ..., label: _Optional[str] = ..., count: _Optional[int] = ...) -> None: ...

class CaseHourCount(_message.Message):
    __slots__ = ("weekday", "hour", "count")
    WEEKDAY_FIELD_NUMBER: _ClassVar[int]
    HOUR_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    weekday: int
    hour: int
    count: int
    def __init__(self, weekday: _Optional[int] = ..., hour: _Optional[int] = ..., count: _Optional[int] = ...) -> None: ...

class CaseTopicCount(_message.Message):
    __slots__ = ("tag", "count", "department_name")
    TAG_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_NAME_FIELD_NUMBER: _ClassVar[int]
    tag: str
    count: int
    department_name: str
    def __init__(self, tag: _Optional[str] = ..., count: _Optional[int] = ..., department_name: _Optional[str] = ...) -> None: ...

class CaseQualityMetrics(_message.Message):
    __slots__ = ("sla_first_response_minutes", "sla_resolution_minutes", "first_response_within_sla", "first_response_measured", "resolution_within_sla", "resolution_measured", "first_contact_resolved", "reopened", "unanswered")
    SLA_FIRST_RESPONSE_MINUTES_FIELD_NUMBER: _ClassVar[int]
    SLA_RESOLUTION_MINUTES_FIELD_NUMBER: _ClassVar[int]
    FIRST_RESPONSE_WITHIN_SLA_FIELD_NUMBER: _ClassVar[int]
    FIRST_RESPONSE_MEASURED_FIELD_NUMBER: _ClassVar[int]
    RESOLUTION_WITHIN_SLA_FIELD_NUMBER: _ClassVar[int]
    RESOLUTION_MEASURED_FIELD_NUMBER: _ClassVar[int]
    FIRST_CONTACT_RESOLVED_FIELD_NUMBER: _ClassVar[int]
    REOPENED_FIELD_NUMBER: _ClassVar[int]
    UNANSWERED_FIELD_NUMBER: _ClassVar[int]
    sla_first_response_minutes: int
    sla_resolution_minutes: int
    first_response_within_sla: int
    first_response_measured: int
    resolution_within_sla: int
    resolution_measured: int
    first_contact_resolved: int
    reopened: int
    unanswered: int
    def __init__(self, sla_first_response_minutes: _Optional[int] = ..., sla_resolution_minutes: _Optional[int] = ..., first_response_within_sla: _Optional[int] = ..., first_response_measured: _Optional[int] = ..., resolution_within_sla: _Optional[int] = ..., resolution_measured: _Optional[int] = ..., first_contact_resolved: _Optional[int] = ..., reopened: _Optional[int] = ..., unanswered: _Optional[int] = ...) -> None: ...

class CaseOldestOpen(_message.Message):
    __slots__ = ("case_id", "number", "age_minutes", "department_name")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    AGE_MINUTES_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_NAME_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    number: int
    age_minutes: float
    department_name: str
    def __init__(self, case_id: _Optional[str] = ..., number: _Optional[int] = ..., age_minutes: _Optional[float] = ..., department_name: _Optional[str] = ...) -> None: ...

class CaseChannelCount(_message.Message):
    __slots__ = ("channel", "count")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    channel: _message_pb2.Channel
    count: int
    def __init__(self, channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., count: _Optional[int] = ...) -> None: ...

class CaseConnectionCount(_message.Message):
    __slots__ = ("channel", "connection_id", "name", "count")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    CONNECTION_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    channel: _message_pb2.Channel
    connection_id: str
    name: str
    count: int
    def __init__(self, channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., connection_id: _Optional[str] = ..., name: _Optional[str] = ..., count: _Optional[int] = ...) -> None: ...

class CaseAiSuggestion(_message.Message):
    __slots__ = ("text", "interaction_id", "created_at", "agent_name", "ai_name", "sources")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    INTERACTION_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    AGENT_NAME_FIELD_NUMBER: _ClassVar[int]
    AI_NAME_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    text: str
    interaction_id: str
    created_at: _timestamp_pb2.Timestamp
    agent_name: str
    ai_name: str
    sources: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, text: _Optional[str] = ..., interaction_id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., agent_name: _Optional[str] = ..., ai_name: _Optional[str] = ..., sources: _Optional[_Iterable[str]] = ...) -> None: ...

class CasePeriodCount(_message.Message):
    __slots__ = ("day", "count")
    DAY_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    day: str
    count: int
    def __init__(self, day: _Optional[str] = ..., count: _Optional[int] = ...) -> None: ...

class CaseTopVisitor(_message.Message):
    __slots__ = ("visitor_id", "visitor_name", "person_id", "cases")
    VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    VISITOR_NAME_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    CASES_FIELD_NUMBER: _ClassVar[int]
    visitor_id: str
    visitor_name: str
    person_id: str
    cases: int
    def __init__(self, visitor_id: _Optional[str] = ..., visitor_name: _Optional[str] = ..., person_id: _Optional[str] = ..., cases: _Optional[int] = ...) -> None: ...

class CaseRatingCount(_message.Message):
    __slots__ = ("rating", "count")
    RATING_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    rating: int
    count: int
    def __init__(self, rating: _Optional[int] = ..., count: _Optional[int] = ...) -> None: ...

class CaseBotUsage(_message.Message):
    __slots__ = ("bot_messages", "bot_tokens", "cases_with_bot", "resolved_without_operator", "handoffs", "avg_handoff_minutes")
    BOT_MESSAGES_FIELD_NUMBER: _ClassVar[int]
    BOT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    CASES_WITH_BOT_FIELD_NUMBER: _ClassVar[int]
    RESOLVED_WITHOUT_OPERATOR_FIELD_NUMBER: _ClassVar[int]
    HANDOFFS_FIELD_NUMBER: _ClassVar[int]
    AVG_HANDOFF_MINUTES_FIELD_NUMBER: _ClassVar[int]
    bot_messages: int
    bot_tokens: int
    cases_with_bot: int
    resolved_without_operator: int
    handoffs: int
    avg_handoff_minutes: float
    def __init__(self, bot_messages: _Optional[int] = ..., bot_tokens: _Optional[int] = ..., cases_with_bot: _Optional[int] = ..., resolved_without_operator: _Optional[int] = ..., handoffs: _Optional[int] = ..., avg_handoff_minutes: _Optional[float] = ...) -> None: ...

class CaseBacklogAge(_message.Message):
    __slots__ = ("bucket", "count")
    BUCKET_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    bucket: str
    count: int
    def __init__(self, bucket: _Optional[str] = ..., count: _Optional[int] = ...) -> None: ...

class CaseMergeAudit(_message.Message):
    __slots__ = ("id", "target_case_id", "source_case_id", "merged_by_user_id", "merged_by_user_name", "merged_at", "reason", "interactions_migrated_count", "is_reverted", "reverted_by_user_id", "reverted_at", "revert_window_until", "basic_fields")
    ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_CASE_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_CASE_ID_FIELD_NUMBER: _ClassVar[int]
    MERGED_BY_USER_ID_FIELD_NUMBER: _ClassVar[int]
    MERGED_BY_USER_NAME_FIELD_NUMBER: _ClassVar[int]
    MERGED_AT_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    INTERACTIONS_MIGRATED_COUNT_FIELD_NUMBER: _ClassVar[int]
    IS_REVERTED_FIELD_NUMBER: _ClassVar[int]
    REVERTED_BY_USER_ID_FIELD_NUMBER: _ClassVar[int]
    REVERTED_AT_FIELD_NUMBER: _ClassVar[int]
    REVERT_WINDOW_UNTIL_FIELD_NUMBER: _ClassVar[int]
    BASIC_FIELDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    target_case_id: str
    source_case_id: str
    merged_by_user_id: str
    merged_by_user_name: str
    merged_at: _timestamp_pb2.Timestamp
    reason: str
    interactions_migrated_count: int
    is_reverted: bool
    reverted_by_user_id: str
    reverted_at: _timestamp_pb2.Timestamp
    revert_window_until: _timestamp_pb2.Timestamp
    basic_fields: _metadata_pb2.BasicFields
    def __init__(self, id: _Optional[str] = ..., target_case_id: _Optional[str] = ..., source_case_id: _Optional[str] = ..., merged_by_user_id: _Optional[str] = ..., merged_by_user_name: _Optional[str] = ..., merged_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., reason: _Optional[str] = ..., interactions_migrated_count: _Optional[int] = ..., is_reverted: _Optional[bool] = ..., reverted_by_user_id: _Optional[str] = ..., reverted_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., revert_window_until: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., basic_fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ...) -> None: ...

class CreateCaseRequest(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class CreateCaseResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class GetCaseRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetCaseResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class ListCaseRequest(_message.Message):
    __slots__ = ("ids", "status", "operator_id", "department_id", "visitor_id", "filter", "channel", "unassigned", "person_id", "queue")
    IDS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_ID_FIELD_NUMBER: _ClassVar[int]
    VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    UNASSIGNED_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    QUEUE_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    status: CaseStatus
    operator_id: str
    department_id: str
    visitor_id: str
    filter: _filter_pb2.Filter
    channel: _message_pb2.Channel
    unassigned: bool
    person_id: str
    queue: CaseQueue
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., status: _Optional[_Union[CaseStatus, str]] = ..., operator_id: _Optional[str] = ..., department_id: _Optional[str] = ..., visitor_id: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., unassigned: _Optional[bool] = ..., person_id: _Optional[str] = ..., queue: _Optional[_Union[CaseQueue, str]] = ...) -> None: ...

class ListCaseResponse(_message.Message):
    __slots__ = ("caseList", "next_page_token", "total_count", "same_contact_counts", "inbox_count", "mine_count", "mine_unread_count", "ai_count", "triage_count")
    class SameContactCountsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    CASELIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    TOTAL_COUNT_FIELD_NUMBER: _ClassVar[int]
    SAME_CONTACT_COUNTS_FIELD_NUMBER: _ClassVar[int]
    INBOX_COUNT_FIELD_NUMBER: _ClassVar[int]
    MINE_COUNT_FIELD_NUMBER: _ClassVar[int]
    MINE_UNREAD_COUNT_FIELD_NUMBER: _ClassVar[int]
    AI_COUNT_FIELD_NUMBER: _ClassVar[int]
    TRIAGE_COUNT_FIELD_NUMBER: _ClassVar[int]
    caseList: _containers.RepeatedCompositeFieldContainer[Case]
    next_page_token: str
    total_count: int
    same_contact_counts: _containers.ScalarMap[str, int]
    inbox_count: int
    mine_count: int
    mine_unread_count: int
    ai_count: int
    triage_count: int
    def __init__(self, caseList: _Optional[_Iterable[_Union[Case, _Mapping]]] = ..., next_page_token: _Optional[str] = ..., total_count: _Optional[int] = ..., same_contact_counts: _Optional[_Mapping[str, int]] = ..., inbox_count: _Optional[int] = ..., mine_count: _Optional[int] = ..., mine_unread_count: _Optional[int] = ..., ai_count: _Optional[int] = ..., triage_count: _Optional[int] = ...) -> None: ...

class UpdateCaseRequest(_message.Message):
    __slots__ = ("id", "case", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    CASE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    case: Case
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., case: _Optional[_Union[Case, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateCaseResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class DeleteCaseRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteCaseResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class SendCaseMessageRequest(_message.Message):
    __slots__ = ("case_id", "content", "channel", "attachments", "reply_to_interaction_id", "template_name", "template_language", "template_params", "sign_with_name", "ai_suggestion_use", "as_assistant", "channel_id")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENTS_FIELD_NUMBER: _ClassVar[int]
    REPLY_TO_INTERACTION_ID_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_NAME_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_PARAMS_FIELD_NUMBER: _ClassVar[int]
    SIGN_WITH_NAME_FIELD_NUMBER: _ClassVar[int]
    AI_SUGGESTION_USE_FIELD_NUMBER: _ClassVar[int]
    AS_ASSISTANT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    content: str
    channel: _message_pb2.Channel
    attachments: _containers.RepeatedCompositeFieldContainer[_interaction_pb2.CaseAttachmentUpload]
    reply_to_interaction_id: str
    template_name: str
    template_language: str
    template_params: _containers.RepeatedScalarFieldContainer[str]
    sign_with_name: bool
    ai_suggestion_use: AiSuggestionUse
    as_assistant: bool
    channel_id: str
    def __init__(self, case_id: _Optional[str] = ..., content: _Optional[str] = ..., channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., attachments: _Optional[_Iterable[_Union[_interaction_pb2.CaseAttachmentUpload, _Mapping]]] = ..., reply_to_interaction_id: _Optional[str] = ..., template_name: _Optional[str] = ..., template_language: _Optional[str] = ..., template_params: _Optional[_Iterable[str]] = ..., sign_with_name: _Optional[bool] = ..., ai_suggestion_use: _Optional[_Union[AiSuggestionUse, str]] = ..., as_assistant: _Optional[bool] = ..., channel_id: _Optional[str] = ...) -> None: ...

class SendCaseMessageResponse(_message.Message):
    __slots__ = ("interaction",)
    INTERACTION_FIELD_NUMBER: _ClassVar[int]
    interaction: _interaction_pb2.CaseInteraction
    def __init__(self, interaction: _Optional[_Union[_interaction_pb2.CaseInteraction, _Mapping]] = ...) -> None: ...

class EditCaseMessageRequest(_message.Message):
    __slots__ = ("case_id", "interaction_id", "content")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    INTERACTION_ID_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    interaction_id: str
    content: str
    def __init__(self, case_id: _Optional[str] = ..., interaction_id: _Optional[str] = ..., content: _Optional[str] = ...) -> None: ...

class EditCaseMessageResponse(_message.Message):
    __slots__ = ("interaction",)
    INTERACTION_FIELD_NUMBER: _ClassVar[int]
    interaction: _interaction_pb2.CaseInteraction
    def __init__(self, interaction: _Optional[_Union[_interaction_pb2.CaseInteraction, _Mapping]] = ...) -> None: ...

class ReactCaseMessageRequest(_message.Message):
    __slots__ = ("case_id", "interaction_id", "emoji")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    INTERACTION_ID_FIELD_NUMBER: _ClassVar[int]
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    interaction_id: str
    emoji: str
    def __init__(self, case_id: _Optional[str] = ..., interaction_id: _Optional[str] = ..., emoji: _Optional[str] = ...) -> None: ...

class ReactCaseMessageResponse(_message.Message):
    __slots__ = ("interaction",)
    INTERACTION_FIELD_NUMBER: _ClassVar[int]
    interaction: _interaction_pb2.CaseInteraction
    def __init__(self, interaction: _Optional[_Union[_interaction_pb2.CaseInteraction, _Mapping]] = ...) -> None: ...

class TranscribeCaseMessageAudioRequest(_message.Message):
    __slots__ = ("case_id", "interaction_id", "attachment_id")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    INTERACTION_ID_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENT_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    interaction_id: str
    attachment_id: str
    def __init__(self, case_id: _Optional[str] = ..., interaction_id: _Optional[str] = ..., attachment_id: _Optional[str] = ...) -> None: ...

class TranscribeCaseMessageAudioResponse(_message.Message):
    __slots__ = ("attachment",)
    ATTACHMENT_FIELD_NUMBER: _ClassVar[int]
    attachment: _interaction_pb2.CaseAttachment
    def __init__(self, attachment: _Optional[_Union[_interaction_pb2.CaseAttachment, _Mapping]] = ...) -> None: ...

class ListCaseAttachmentLinksRequest(_message.Message):
    __slots__ = ("case_id", "file_ids")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    file_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, case_id: _Optional[str] = ..., file_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class CaseAttachmentLink(_message.Message):
    __slots__ = ("file_id", "link", "header_name", "header_value")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    LINK_FIELD_NUMBER: _ClassVar[int]
    HEADER_NAME_FIELD_NUMBER: _ClassVar[int]
    HEADER_VALUE_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    link: str
    header_name: str
    header_value: str
    def __init__(self, file_id: _Optional[str] = ..., link: _Optional[str] = ..., header_name: _Optional[str] = ..., header_value: _Optional[str] = ...) -> None: ...

class ListCaseAttachmentLinksResponse(_message.Message):
    __slots__ = ("links",)
    LINKS_FIELD_NUMBER: _ClassVar[int]
    links: _containers.RepeatedCompositeFieldContainer[CaseAttachmentLink]
    def __init__(self, links: _Optional[_Iterable[_Union[CaseAttachmentLink, _Mapping]]] = ...) -> None: ...

class DeleteCaseMessageRequest(_message.Message):
    __slots__ = ("case_id", "interaction_id")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    INTERACTION_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    interaction_id: str
    def __init__(self, case_id: _Optional[str] = ..., interaction_id: _Optional[str] = ...) -> None: ...

class DeleteCaseMessageResponse(_message.Message):
    __slots__ = ("interaction",)
    INTERACTION_FIELD_NUMBER: _ClassVar[int]
    interaction: _interaction_pb2.CaseInteraction
    def __init__(self, interaction: _Optional[_Union[_interaction_pb2.CaseInteraction, _Mapping]] = ...) -> None: ...

class ReceiveCaseMessageRequest(_message.Message):
    __slots__ = ("visitor_external_id", "visitor_name", "visitor_email", "visitor_phone", "content", "channel", "attachments", "channel_metadata", "widget_config_id", "visitor_metadata", "case_id", "integration_id", "reply_to_interaction_id", "channel_id", "subject", "origin")
    class ChannelMetadataEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    VISITOR_EXTERNAL_ID_FIELD_NUMBER: _ClassVar[int]
    VISITOR_NAME_FIELD_NUMBER: _ClassVar[int]
    VISITOR_EMAIL_FIELD_NUMBER: _ClassVar[int]
    VISITOR_PHONE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENTS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_METADATA_FIELD_NUMBER: _ClassVar[int]
    WIDGET_CONFIG_ID_FIELD_NUMBER: _ClassVar[int]
    VISITOR_METADATA_FIELD_NUMBER: _ClassVar[int]
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    REPLY_TO_INTERACTION_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    visitor_external_id: str
    visitor_name: str
    visitor_email: str
    visitor_phone: str
    content: str
    channel: _message_pb2.Channel
    attachments: _containers.RepeatedCompositeFieldContainer[_interaction_pb2.CaseAttachmentUpload]
    channel_metadata: _containers.ScalarMap[str, str]
    widget_config_id: str
    visitor_metadata: VisitorMetadata
    case_id: str
    integration_id: str
    reply_to_interaction_id: str
    channel_id: str
    subject: str
    origin: _containers.RepeatedCompositeFieldContainer[_visitor_pb2.CustomDataField]
    def __init__(self, visitor_external_id: _Optional[str] = ..., visitor_name: _Optional[str] = ..., visitor_email: _Optional[str] = ..., visitor_phone: _Optional[str] = ..., content: _Optional[str] = ..., channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., attachments: _Optional[_Iterable[_Union[_interaction_pb2.CaseAttachmentUpload, _Mapping]]] = ..., channel_metadata: _Optional[_Mapping[str, str]] = ..., widget_config_id: _Optional[str] = ..., visitor_metadata: _Optional[_Union[VisitorMetadata, _Mapping]] = ..., case_id: _Optional[str] = ..., integration_id: _Optional[str] = ..., reply_to_interaction_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., subject: _Optional[str] = ..., origin: _Optional[_Iterable[_Union[_visitor_pb2.CustomDataField, _Mapping]]] = ...) -> None: ...

class ListCaseMessagesRequest(_message.Message):
    __slots__ = ("case_id", "limit", "before_id", "mark_read")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    BEFORE_ID_FIELD_NUMBER: _ClassVar[int]
    MARK_READ_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    limit: int
    before_id: str
    mark_read: bool
    def __init__(self, case_id: _Optional[str] = ..., limit: _Optional[int] = ..., before_id: _Optional[str] = ..., mark_read: _Optional[bool] = ...) -> None: ...

class ListCaseMessagesResponse(_message.Message):
    __slots__ = ("interactions", "has_more")
    INTERACTIONS_FIELD_NUMBER: _ClassVar[int]
    HAS_MORE_FIELD_NUMBER: _ClassVar[int]
    interactions: _containers.RepeatedCompositeFieldContainer[_interaction_pb2.CaseInteraction]
    has_more: bool
    def __init__(self, interactions: _Optional[_Iterable[_Union[_interaction_pb2.CaseInteraction, _Mapping]]] = ..., has_more: _Optional[bool] = ...) -> None: ...

class ReceiveCaseMessageResponse(_message.Message):
    __slots__ = ("case", "interaction", "is_new_case", "bot_replied", "pending_selection", "pending_cases")
    CASE_FIELD_NUMBER: _ClassVar[int]
    INTERACTION_FIELD_NUMBER: _ClassVar[int]
    IS_NEW_CASE_FIELD_NUMBER: _ClassVar[int]
    BOT_REPLIED_FIELD_NUMBER: _ClassVar[int]
    PENDING_SELECTION_FIELD_NUMBER: _ClassVar[int]
    PENDING_CASES_FIELD_NUMBER: _ClassVar[int]
    case: Case
    interaction: _interaction_pb2.CaseInteraction
    is_new_case: bool
    bot_replied: bool
    pending_selection: bool
    pending_cases: _containers.RepeatedCompositeFieldContainer[CaseSummary]
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ..., interaction: _Optional[_Union[_interaction_pb2.CaseInteraction, _Mapping]] = ..., is_new_case: _Optional[bool] = ..., bot_replied: _Optional[bool] = ..., pending_selection: _Optional[bool] = ..., pending_cases: _Optional[_Iterable[_Union[CaseSummary, _Mapping]]] = ...) -> None: ...

class CaseSummary(_message.Message):
    __slots__ = ("id", "status", "last_message_preview", "last_message_at", "created_at", "channel_origin", "department_name", "operator_name", "title", "unread_count")
    ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_PREVIEW_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ORIGIN_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_NAME_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    UNREAD_COUNT_FIELD_NUMBER: _ClassVar[int]
    id: str
    status: CaseStatus
    last_message_preview: str
    last_message_at: _timestamp_pb2.Timestamp
    created_at: _timestamp_pb2.Timestamp
    channel_origin: _message_pb2.Channel
    department_name: str
    operator_name: str
    title: str
    unread_count: int
    def __init__(self, id: _Optional[str] = ..., status: _Optional[_Union[CaseStatus, str]] = ..., last_message_preview: _Optional[str] = ..., last_message_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., channel_origin: _Optional[_Union[_message_pb2.Channel, str]] = ..., department_name: _Optional[str] = ..., operator_name: _Optional[str] = ..., title: _Optional[str] = ..., unread_count: _Optional[int] = ...) -> None: ...

class ListVisitorOpenCasesRequest(_message.Message):
    __slots__ = ("visitor_external_id", "channel", "widget_config_id")
    VISITOR_EXTERNAL_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    WIDGET_CONFIG_ID_FIELD_NUMBER: _ClassVar[int]
    visitor_external_id: str
    channel: _message_pb2.Channel
    widget_config_id: str
    def __init__(self, visitor_external_id: _Optional[str] = ..., channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., widget_config_id: _Optional[str] = ...) -> None: ...

class ListVisitorOpenCasesResponse(_message.Message):
    __slots__ = ("cases", "visitor_id")
    CASES_FIELD_NUMBER: _ClassVar[int]
    VISITOR_ID_FIELD_NUMBER: _ClassVar[int]
    cases: _containers.RepeatedCompositeFieldContainer[CaseSummary]
    visitor_id: str
    def __init__(self, cases: _Optional[_Iterable[_Union[CaseSummary, _Mapping]]] = ..., visitor_id: _Optional[str] = ...) -> None: ...

class TransferCaseRequest(_message.Message):
    __slots__ = ("case_id", "target_operator_id", "target_department_id", "reason")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_DEPARTMENT_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    target_operator_id: str
    target_department_id: str
    reason: str
    def __init__(self, case_id: _Optional[str] = ..., target_operator_id: _Optional[str] = ..., target_department_id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class TransferCaseResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class CancelTransferRequest(_message.Message):
    __slots__ = ("case_id",)
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    def __init__(self, case_id: _Optional[str] = ...) -> None: ...

class CancelTransferResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class ResolveCaseRequest(_message.Message):
    __slots__ = ("case_id", "resolution_note")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    RESOLUTION_NOTE_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    resolution_note: str
    def __init__(self, case_id: _Optional[str] = ..., resolution_note: _Optional[str] = ...) -> None: ...

class ResolveCaseResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class CloseCaseRequest(_message.Message):
    __slots__ = ("case_id", "close_reason", "spam", "block")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    CLOSE_REASON_FIELD_NUMBER: _ClassVar[int]
    SPAM_FIELD_NUMBER: _ClassVar[int]
    BLOCK_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    close_reason: str
    spam: bool
    block: bool
    def __init__(self, case_id: _Optional[str] = ..., close_reason: _Optional[str] = ..., spam: _Optional[bool] = ..., block: _Optional[bool] = ...) -> None: ...

class CloseCaseResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class ReopenCaseRequest(_message.Message):
    __slots__ = ("case_id", "reopen_reason")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    REOPEN_REASON_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    reopen_reason: str
    def __init__(self, case_id: _Optional[str] = ..., reopen_reason: _Optional[str] = ...) -> None: ...

class ReopenCaseResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class AssignCaseRequest(_message.Message):
    __slots__ = ("case_id", "operator_id")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    operator_id: str
    def __init__(self, case_id: _Optional[str] = ..., operator_id: _Optional[str] = ...) -> None: ...

class AssignCaseResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class AcceptRingRequest(_message.Message):
    __slots__ = ("case_id",)
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    def __init__(self, case_id: _Optional[str] = ...) -> None: ...

class AcceptRingResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class RejectRingRequest(_message.Message):
    __slots__ = ("case_id",)
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    def __init__(self, case_id: _Optional[str] = ...) -> None: ...

class RejectRingResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class CaseOperatorRef(_message.Message):
    __slots__ = ("id", "name")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class JoinCaseRequest(_message.Message):
    __slots__ = ("case_id",)
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    def __init__(self, case_id: _Optional[str] = ...) -> None: ...

class JoinCaseResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class LeaveCaseRequest(_message.Message):
    __slots__ = ("case_id",)
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    def __init__(self, case_id: _Optional[str] = ...) -> None: ...

class LeaveCaseResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class InviteCaseOperatorRequest(_message.Message):
    __slots__ = ("case_id", "operator_id")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    operator_id: str
    def __init__(self, case_id: _Optional[str] = ..., operator_id: _Optional[str] = ...) -> None: ...

class InviteCaseOperatorResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class RemoveCaseOperatorRequest(_message.Message):
    __slots__ = ("case_id", "operator_id")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    operator_id: str
    def __init__(self, case_id: _Optional[str] = ..., operator_id: _Optional[str] = ...) -> None: ...

class RemoveCaseOperatorResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class SendCaseTypingRequest(_message.Message):
    __slots__ = ("case_id",)
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    def __init__(self, case_id: _Optional[str] = ...) -> None: ...

class SendCaseTypingResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UpdateOperatorPresenceRequest(_message.Message):
    __slots__ = ("available", "leaving", "viewing_case_id", "screen_id")
    AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    LEAVING_FIELD_NUMBER: _ClassVar[int]
    VIEWING_CASE_ID_FIELD_NUMBER: _ClassVar[int]
    SCREEN_ID_FIELD_NUMBER: _ClassVar[int]
    available: bool
    leaving: bool
    viewing_case_id: str
    screen_id: str
    def __init__(self, available: _Optional[bool] = ..., leaving: _Optional[bool] = ..., viewing_case_id: _Optional[str] = ..., screen_id: _Optional[str] = ...) -> None: ...

class UpdateOperatorPresenceResponse(_message.Message):
    __slots__ = ("available_operator_count", "viewing")
    AVAILABLE_OPERATOR_COUNT_FIELD_NUMBER: _ClassVar[int]
    VIEWING_FIELD_NUMBER: _ClassVar[int]
    available_operator_count: int
    viewing: _containers.RepeatedCompositeFieldContainer[OperatorViewing]
    def __init__(self, available_operator_count: _Optional[int] = ..., viewing: _Optional[_Iterable[_Union[OperatorViewing, _Mapping]]] = ...) -> None: ...

class OperatorViewing(_message.Message):
    __slots__ = ("operator_id", "case_id")
    OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    operator_id: str
    case_id: str
    def __init__(self, operator_id: _Optional[str] = ..., case_id: _Optional[str] = ...) -> None: ...

class LinkCasesRequest(_message.Message):
    __slots__ = ("case_id", "linked_case_id")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    LINKED_CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    linked_case_id: str
    def __init__(self, case_id: _Optional[str] = ..., linked_case_id: _Optional[str] = ...) -> None: ...

class LinkCasesResponse(_message.Message):
    __slots__ = ("case", "linked_case")
    CASE_FIELD_NUMBER: _ClassVar[int]
    LINKED_CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    linked_case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ..., linked_case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class UnlinkCasesRequest(_message.Message):
    __slots__ = ("case_id", "linked_case_id")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    LINKED_CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    linked_case_id: str
    def __init__(self, case_id: _Optional[str] = ..., linked_case_id: _Optional[str] = ...) -> None: ...

class UnlinkCasesResponse(_message.Message):
    __slots__ = ("case", "linked_case")
    CASE_FIELD_NUMBER: _ClassVar[int]
    LINKED_CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    linked_case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ..., linked_case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class ListSameContactCasesRequest(_message.Message):
    __slots__ = ("case_id",)
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    def __init__(self, case_id: _Optional[str] = ...) -> None: ...

class ListSameContactCasesResponse(_message.Message):
    __slots__ = ("cases",)
    CASES_FIELD_NUMBER: _ClassVar[int]
    cases: _containers.RepeatedCompositeFieldContainer[Case]
    def __init__(self, cases: _Optional[_Iterable[_Union[Case, _Mapping]]] = ...) -> None: ...

class DismissSameContactRequest(_message.Message):
    __slots__ = ("case_id", "other_case_id")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    OTHER_CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    other_case_id: str
    def __init__(self, case_id: _Optional[str] = ..., other_case_id: _Optional[str] = ...) -> None: ...

class DismissSameContactResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class ListCaseReplyChannelsRequest(_message.Message):
    __slots__ = ("case_id",)
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    def __init__(self, case_id: _Optional[str] = ...) -> None: ...

class ListCaseReplyChannelsResponse(_message.Message):
    __slots__ = ("channels",)
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    channels: _containers.RepeatedCompositeFieldContainer[CaseReplyChannel]
    def __init__(self, channels: _Optional[_Iterable[_Union[CaseReplyChannel, _Mapping]]] = ...) -> None: ...

class CaseReplyChannel(_message.Message):
    __slots__ = ("channel", "recipient", "sent_message_locked", "channel_id", "channel_name")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    RECIPIENT_FIELD_NUMBER: _ClassVar[int]
    SENT_MESSAGE_LOCKED_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_NAME_FIELD_NUMBER: _ClassVar[int]
    channel: _message_pb2.Channel
    recipient: str
    sent_message_locked: bool
    channel_id: str
    channel_name: str
    def __init__(self, channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., recipient: _Optional[str] = ..., sent_message_locked: _Optional[bool] = ..., channel_id: _Optional[str] = ..., channel_name: _Optional[str] = ...) -> None: ...

class DismissSuspectRequest(_message.Message):
    __slots__ = ("case_id",)
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    def __init__(self, case_id: _Optional[str] = ...) -> None: ...

class DismissSuspectResponse(_message.Message):
    __slots__ = ("case",)
    CASE_FIELD_NUMBER: _ClassVar[int]
    case: Case
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ...) -> None: ...

class IceServer(_message.Message):
    __slots__ = ("urls", "username", "credential")
    URLS_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    CREDENTIAL_FIELD_NUMBER: _ClassVar[int]
    urls: _containers.RepeatedScalarFieldContainer[str]
    username: str
    credential: str
    def __init__(self, urls: _Optional[_Iterable[str]] = ..., username: _Optional[str] = ..., credential: _Optional[str] = ...) -> None: ...

class StartCallRequest(_message.Message):
    __slots__ = ("case_id", "kind")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    kind: CallKind
    def __init__(self, case_id: _Optional[str] = ..., kind: _Optional[_Union[CallKind, str]] = ...) -> None: ...

class StartCallResponse(_message.Message):
    __slots__ = ("interaction", "ice_servers")
    INTERACTION_FIELD_NUMBER: _ClassVar[int]
    ICE_SERVERS_FIELD_NUMBER: _ClassVar[int]
    interaction: _interaction_pb2.CaseInteraction
    ice_servers: _containers.RepeatedCompositeFieldContainer[IceServer]
    def __init__(self, interaction: _Optional[_Union[_interaction_pb2.CaseInteraction, _Mapping]] = ..., ice_servers: _Optional[_Iterable[_Union[IceServer, _Mapping]]] = ...) -> None: ...

class AcceptCallRequest(_message.Message):
    __slots__ = ("case_id", "call_id")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    CALL_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    call_id: str
    def __init__(self, case_id: _Optional[str] = ..., call_id: _Optional[str] = ...) -> None: ...

class AcceptCallResponse(_message.Message):
    __slots__ = ("interaction", "ice_servers")
    INTERACTION_FIELD_NUMBER: _ClassVar[int]
    ICE_SERVERS_FIELD_NUMBER: _ClassVar[int]
    interaction: _interaction_pb2.CaseInteraction
    ice_servers: _containers.RepeatedCompositeFieldContainer[IceServer]
    def __init__(self, interaction: _Optional[_Union[_interaction_pb2.CaseInteraction, _Mapping]] = ..., ice_servers: _Optional[_Iterable[_Union[IceServer, _Mapping]]] = ...) -> None: ...

class RejectCallRequest(_message.Message):
    __slots__ = ("case_id", "call_id")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    CALL_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    call_id: str
    def __init__(self, case_id: _Optional[str] = ..., call_id: _Optional[str] = ...) -> None: ...

class RejectCallResponse(_message.Message):
    __slots__ = ("interaction",)
    INTERACTION_FIELD_NUMBER: _ClassVar[int]
    interaction: _interaction_pb2.CaseInteraction
    def __init__(self, interaction: _Optional[_Union[_interaction_pb2.CaseInteraction, _Mapping]] = ...) -> None: ...

class EndCallRequest(_message.Message):
    __slots__ = ("case_id", "call_id", "reason")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    CALL_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    call_id: str
    reason: str
    def __init__(self, case_id: _Optional[str] = ..., call_id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class EndCallResponse(_message.Message):
    __slots__ = ("interaction",)
    INTERACTION_FIELD_NUMBER: _ClassVar[int]
    interaction: _interaction_pb2.CaseInteraction
    def __init__(self, interaction: _Optional[_Union[_interaction_pb2.CaseInteraction, _Mapping]] = ...) -> None: ...

class CallSignalRequest(_message.Message):
    __slots__ = ("case_id", "call_id", "signal")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    CALL_ID_FIELD_NUMBER: _ClassVar[int]
    SIGNAL_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    call_id: str
    signal: str
    def __init__(self, case_id: _Optional[str] = ..., call_id: _Optional[str] = ..., signal: _Optional[str] = ...) -> None: ...

class CallSignalResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartPhoneCallRequest(_message.Message):
    __slots__ = ("case_id", "phone", "sdp")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    SDP_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    phone: str
    sdp: str
    def __init__(self, case_id: _Optional[str] = ..., phone: _Optional[str] = ..., sdp: _Optional[str] = ...) -> None: ...

class StartPhoneCallResponse(_message.Message):
    __slots__ = ("interaction", "sdp")
    INTERACTION_FIELD_NUMBER: _ClassVar[int]
    SDP_FIELD_NUMBER: _ClassVar[int]
    interaction: _interaction_pb2.CaseInteraction
    sdp: str
    def __init__(self, interaction: _Optional[_Union[_interaction_pb2.CaseInteraction, _Mapping]] = ..., sdp: _Optional[str] = ...) -> None: ...

class AnswerPhoneCallRequest(_message.Message):
    __slots__ = ("case_id", "call_id", "sdp")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    CALL_ID_FIELD_NUMBER: _ClassVar[int]
    SDP_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    call_id: str
    sdp: str
    def __init__(self, case_id: _Optional[str] = ..., call_id: _Optional[str] = ..., sdp: _Optional[str] = ...) -> None: ...

class AnswerPhoneCallResponse(_message.Message):
    __slots__ = ("interaction", "sdp")
    INTERACTION_FIELD_NUMBER: _ClassVar[int]
    SDP_FIELD_NUMBER: _ClassVar[int]
    interaction: _interaction_pb2.CaseInteraction
    sdp: str
    def __init__(self, interaction: _Optional[_Union[_interaction_pb2.CaseInteraction, _Mapping]] = ..., sdp: _Optional[str] = ...) -> None: ...

class LogPhoneCallRequest(_message.Message):
    __slots__ = ("case_id", "phone", "app")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    APP_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    phone: str
    app: PhoneCallApp
    def __init__(self, case_id: _Optional[str] = ..., phone: _Optional[str] = ..., app: _Optional[_Union[PhoneCallApp, str]] = ...) -> None: ...

class LogPhoneCallResponse(_message.Message):
    __slots__ = ("interaction",)
    INTERACTION_FIELD_NUMBER: _ClassVar[int]
    interaction: _interaction_pb2.CaseInteraction
    def __init__(self, interaction: _Optional[_Union[_interaction_pb2.CaseInteraction, _Mapping]] = ...) -> None: ...

class AddNoteRequest(_message.Message):
    __slots__ = ("case_id", "content")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    content: str
    def __init__(self, case_id: _Optional[str] = ..., content: _Optional[str] = ...) -> None: ...

class AddNoteResponse(_message.Message):
    __slots__ = ("interaction",)
    INTERACTION_FIELD_NUMBER: _ClassVar[int]
    interaction: _interaction_pb2.CaseInteraction
    def __init__(self, interaction: _Optional[_Union[_interaction_pb2.CaseInteraction, _Mapping]] = ...) -> None: ...

class MergeCaseRequest(_message.Message):
    __slots__ = ("target_id", "source_id", "reason", "merge_visitors")
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    MERGE_VISITORS_FIELD_NUMBER: _ClassVar[int]
    target_id: str
    source_id: str
    reason: str
    merge_visitors: bool
    def __init__(self, target_id: _Optional[str] = ..., source_id: _Optional[str] = ..., reason: _Optional[str] = ..., merge_visitors: _Optional[bool] = ...) -> None: ...

class MergeCaseResponse(_message.Message):
    __slots__ = ("audit_id", "interactions_migrated_count", "revert_window_until", "visitor_merge_audit_id")
    AUDIT_ID_FIELD_NUMBER: _ClassVar[int]
    INTERACTIONS_MIGRATED_COUNT_FIELD_NUMBER: _ClassVar[int]
    REVERT_WINDOW_UNTIL_FIELD_NUMBER: _ClassVar[int]
    VISITOR_MERGE_AUDIT_ID_FIELD_NUMBER: _ClassVar[int]
    audit_id: str
    interactions_migrated_count: int
    revert_window_until: _timestamp_pb2.Timestamp
    visitor_merge_audit_id: str
    def __init__(self, audit_id: _Optional[str] = ..., interactions_migrated_count: _Optional[int] = ..., revert_window_until: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., visitor_merge_audit_id: _Optional[str] = ...) -> None: ...

class RevertCaseMergeRequest(_message.Message):
    __slots__ = ("audit_id", "reason")
    AUDIT_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    audit_id: str
    reason: str
    def __init__(self, audit_id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class RevertCaseMergeResponse(_message.Message):
    __slots__ = ("success",)
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    success: bool
    def __init__(self, success: _Optional[bool] = ...) -> None: ...

class ListCaseMergeAuditRequest(_message.Message):
    __slots__ = ("filter", "target_case_id", "source_case_id")
    FILTER_FIELD_NUMBER: _ClassVar[int]
    TARGET_CASE_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_CASE_ID_FIELD_NUMBER: _ClassVar[int]
    filter: _filter_pb2.Filter
    target_case_id: str
    source_case_id: str
    def __init__(self, filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., target_case_id: _Optional[str] = ..., source_case_id: _Optional[str] = ...) -> None: ...

class ListCaseMergeAuditResponse(_message.Message):
    __slots__ = ("caseMergeAuditList", "next_page_token", "total_count")
    CASEMERGEAUDITLIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    TOTAL_COUNT_FIELD_NUMBER: _ClassVar[int]
    caseMergeAuditList: _containers.RepeatedCompositeFieldContainer[CaseMergeAudit]
    next_page_token: str
    total_count: int
    def __init__(self, caseMergeAuditList: _Optional[_Iterable[_Union[CaseMergeAudit, _Mapping]]] = ..., next_page_token: _Optional[str] = ..., total_count: _Optional[int] = ...) -> None: ...

class GetCaseMergeAuditRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetCaseMergeAuditResponse(_message.Message):
    __slots__ = ("caseMergeAudit",)
    CASEMERGEAUDIT_FIELD_NUMBER: _ClassVar[int]
    caseMergeAudit: CaseMergeAudit
    def __init__(self, caseMergeAudit: _Optional[_Union[CaseMergeAudit, _Mapping]] = ...) -> None: ...

class CaseWithInteractions(_message.Message):
    __slots__ = ("case", "interactions", "visitor")
    CASE_FIELD_NUMBER: _ClassVar[int]
    INTERACTIONS_FIELD_NUMBER: _ClassVar[int]
    VISITOR_FIELD_NUMBER: _ClassVar[int]
    case: Case
    interactions: _containers.RepeatedCompositeFieldContainer[_interaction_pb2.CaseInteraction]
    visitor: _visitor_pb2.Visitor
    def __init__(self, case: _Optional[_Union[Case, _Mapping]] = ..., interactions: _Optional[_Iterable[_Union[_interaction_pb2.CaseInteraction, _Mapping]]] = ..., visitor: _Optional[_Union[_visitor_pb2.Visitor, _Mapping]] = ...) -> None: ...

class ExportCasesRequest(_message.Message):
    __slots__ = ("format", "filter", "ids", "include_metadata")
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    IDS_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_METADATA_FIELD_NUMBER: _ClassVar[int]
    format: _exports_pb2.ExportFormat
    filter: _filter_pb2.Filter
    ids: _containers.RepeatedScalarFieldContainer[str]
    include_metadata: bool
    def __init__(self, format: _Optional[_Union[_exports_pb2.ExportFormat, str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., ids: _Optional[_Iterable[str]] = ..., include_metadata: _Optional[bool] = ...) -> None: ...

class ExportCasesResponse(_message.Message):
    __slots__ = ("export",)
    EXPORT_FIELD_NUMBER: _ClassVar[int]
    export: _exports_pb2.ExportResponse
    def __init__(self, export: _Optional[_Union[_exports_pb2.ExportResponse, _Mapping]] = ...) -> None: ...

class ImportCasesRequest(_message.Message):
    __slots__ = ("file_string", "file_name", "cases", "validate_only")
    FILE_STRING_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    CASES_FIELD_NUMBER: _ClassVar[int]
    VALIDATE_ONLY_FIELD_NUMBER: _ClassVar[int]
    file_string: str
    file_name: str
    cases: _containers.RepeatedCompositeFieldContainer[CaseWithInteractions]
    validate_only: bool
    def __init__(self, file_string: _Optional[str] = ..., file_name: _Optional[str] = ..., cases: _Optional[_Iterable[_Union[CaseWithInteractions, _Mapping]]] = ..., validate_only: _Optional[bool] = ...) -> None: ...

class ImportCasesResponse(_message.Message):
    __slots__ = ("result", "success", "failed", "total", "errors", "skipped")
    RESULT_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    FAILED_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    ERRORS_FIELD_NUMBER: _ClassVar[int]
    SKIPPED_FIELD_NUMBER: _ClassVar[int]
    result: str
    success: int
    failed: int
    total: int
    errors: _containers.RepeatedScalarFieldContainer[str]
    skipped: int
    def __init__(self, result: _Optional[str] = ..., success: _Optional[int] = ..., failed: _Optional[int] = ..., total: _Optional[int] = ..., errors: _Optional[_Iterable[str]] = ..., skipped: _Optional[int] = ...) -> None: ...

class SugereRespostaIaRequest(_message.Message):
    __slots__ = ("case_id", "instrucao")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    INSTRUCAO_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    instrucao: str
    def __init__(self, case_id: _Optional[str] = ..., instrucao: _Optional[str] = ...) -> None: ...

class ArtigoUsadoIa(_message.Message):
    __slots__ = ("id", "titulo")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITULO_FIELD_NUMBER: _ClassVar[int]
    id: str
    titulo: str
    def __init__(self, id: _Optional[str] = ..., titulo: _Optional[str] = ...) -> None: ...

class SugereRespostaIaResponse(_message.Message):
    __slots__ = ("texto", "artigos", "sugestao")
    TEXTO_FIELD_NUMBER: _ClassVar[int]
    ARTIGOS_FIELD_NUMBER: _ClassVar[int]
    SUGESTAO_FIELD_NUMBER: _ClassVar[int]
    texto: str
    artigos: _containers.RepeatedCompositeFieldContainer[ArtigoUsadoIa]
    sugestao: CaseAiSuggestion
    def __init__(self, texto: _Optional[str] = ..., artigos: _Optional[_Iterable[_Union[ArtigoUsadoIa, _Mapping]]] = ..., sugestao: _Optional[_Union[CaseAiSuggestion, _Mapping]] = ...) -> None: ...

class ResumeIaRequest(_message.Message):
    __slots__ = ("case_id", "exclude_internal")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    EXCLUDE_INTERNAL_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    exclude_internal: bool
    def __init__(self, case_id: _Optional[str] = ..., exclude_internal: _Optional[bool] = ...) -> None: ...

class ResumeIaResponse(_message.Message):
    __slots__ = ("resumo",)
    RESUMO_FIELD_NUMBER: _ClassVar[int]
    resumo: str
    def __init__(self, resumo: _Optional[str] = ...) -> None: ...

class SuggestAiTitleRequest(_message.Message):
    __slots__ = ("case_id",)
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    def __init__(self, case_id: _Optional[str] = ...) -> None: ...

class SuggestAiTitleResponse(_message.Message):
    __slots__ = ("title",)
    TITLE_FIELD_NUMBER: _ClassVar[int]
    title: str
    def __init__(self, title: _Optional[str] = ...) -> None: ...

class SugereLicoesIaRequest(_message.Message):
    __slots__ = ("case_id",)
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    def __init__(self, case_id: _Optional[str] = ...) -> None: ...

class SugereLicoesIaResponse(_message.Message):
    __slots__ = ("agent_id", "agent_name", "lessons")
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_NAME_FIELD_NUMBER: _ClassVar[int]
    LESSONS_FIELD_NUMBER: _ClassVar[int]
    agent_id: str
    agent_name: str
    lessons: _containers.RepeatedCompositeFieldContainer[_lesson_pb2.AgentLesson]
    def __init__(self, agent_id: _Optional[str] = ..., agent_name: _Optional[str] = ..., lessons: _Optional[_Iterable[_Union[_lesson_pb2.AgentLesson, _Mapping]]] = ...) -> None: ...

class CaseReportRequest(_message.Message):
    __slots__ = ("report_name", "filter")
    REPORT_NAME_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    report_name: str
    filter: _filter_pb2.Filter
    def __init__(self, report_name: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class CaseReportRow(_message.Message):
    __slots__ = ("key", "label", "detail", "cases", "open_cases", "resolved_cases", "avg_first_response_minutes", "avg_resolution_minutes", "avg_rating", "rating_count")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    CASES_FIELD_NUMBER: _ClassVar[int]
    OPEN_CASES_FIELD_NUMBER: _ClassVar[int]
    RESOLVED_CASES_FIELD_NUMBER: _ClassVar[int]
    AVG_FIRST_RESPONSE_MINUTES_FIELD_NUMBER: _ClassVar[int]
    AVG_RESOLUTION_MINUTES_FIELD_NUMBER: _ClassVar[int]
    AVG_RATING_FIELD_NUMBER: _ClassVar[int]
    RATING_COUNT_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    detail: str
    cases: int
    open_cases: int
    resolved_cases: int
    avg_first_response_minutes: float
    avg_resolution_minutes: float
    avg_rating: float
    rating_count: int
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., detail: _Optional[str] = ..., cases: _Optional[int] = ..., open_cases: _Optional[int] = ..., resolved_cases: _Optional[int] = ..., avg_first_response_minutes: _Optional[float] = ..., avg_resolution_minutes: _Optional[float] = ..., avg_rating: _Optional[float] = ..., rating_count: _Optional[int] = ...) -> None: ...

class CaseReportResponse(_message.Message):
    __slots__ = ("response", "rows", "total")
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    ROWS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    response: _report_pb2.Response
    rows: _containers.RepeatedCompositeFieldContainer[CaseReportRow]
    total: CaseReportRow
    def __init__(self, response: _Optional[_Union[_report_pb2.Response, _Mapping]] = ..., rows: _Optional[_Iterable[_Union[CaseReportRow, _Mapping]]] = ..., total: _Optional[_Union[CaseReportRow, _Mapping]] = ...) -> None: ...

class MoveCasesFromDeletedIntegrationRequest(_message.Message):
    __slots__ = ("to_integration_id",)
    TO_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    to_integration_id: str
    def __init__(self, to_integration_id: _Optional[str] = ...) -> None: ...

class MoveCasesFromDeletedIntegrationResponse(_message.Message):
    __slots__ = ("moved_cases", "moved_channels")
    MOVED_CASES_FIELD_NUMBER: _ClassVar[int]
    MOVED_CHANNELS_FIELD_NUMBER: _ClassVar[int]
    moved_cases: int
    moved_channels: int
    def __init__(self, moved_cases: _Optional[int] = ..., moved_channels: _Optional[int] = ...) -> None: ...
