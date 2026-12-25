import datetime

from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.apps.message import message_pb2 as _message_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AutomationEvent(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AUTOMATION_EVENT_UNSPECIFIED: _ClassVar[AutomationEvent]
    AUTOMATION_EVENT_CASE_CREATED: _ClassVar[AutomationEvent]
    AUTOMATION_EVENT_MESSAGE_CREATED: _ClassVar[AutomationEvent]
    AUTOMATION_EVENT_CASE_UPDATED: _ClassVar[AutomationEvent]
    AUTOMATION_EVENT_VISITOR_BROWSING: _ClassVar[AutomationEvent]
    AUTOMATION_EVENT_CUSTOMER_NO_REPLY: _ClassVar[AutomationEvent]
    AUTOMATION_EVENT_OPERATOR_NO_REPLY: _ClassVar[AutomationEvent]
    AUTOMATION_EVENT_CASE_RESOLVED: _ClassVar[AutomationEvent]
    AUTOMATION_EVENT_CASE_INACTIVE_CLOSED: _ClassVar[AutomationEvent]

class AutomationConditionField(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AUTOMATION_CONDITION_FIELD_UNSPECIFIED: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_CHANNEL: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_CONTENT: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_PRIORITY: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_STATUS: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_DEPARTMENT_ID: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_OPERATOR_ID: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_BUSINESS_HOURS: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_VISITOR_EMAIL: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_VISITOR_CITY: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_VISITOR_COUNTRY: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_VISITOR_PAGE_URL: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_VISITOR_PAGE_TITLE: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_VISITOR_PAGE_VIEWS: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_OPERATORS_ONLINE: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_TIME_OF_DAY: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_DAY_OF_WEEK: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_SECONDS_WAITING: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_VISITOR_SECONDS_ON_PAGE: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_TAG: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_AI_INTENT: _ClassVar[AutomationConditionField]
    AUTOMATION_CONDITION_FIELD_OPEN_DEAL: _ClassVar[AutomationConditionField]

class AutomationConditionOp(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AUTOMATION_CONDITION_OP_UNSPECIFIED: _ClassVar[AutomationConditionOp]
    AUTOMATION_CONDITION_OP_EQ: _ClassVar[AutomationConditionOp]
    AUTOMATION_CONDITION_OP_NE: _ClassVar[AutomationConditionOp]
    AUTOMATION_CONDITION_OP_CONTAINS: _ClassVar[AutomationConditionOp]
    AUTOMATION_CONDITION_OP_NOT_CONTAINS: _ClassVar[AutomationConditionOp]
    AUTOMATION_CONDITION_OP_STARTS_WITH: _ClassVar[AutomationConditionOp]
    AUTOMATION_CONDITION_OP_IN: _ClassVar[AutomationConditionOp]
    AUTOMATION_CONDITION_OP_GT: _ClassVar[AutomationConditionOp]
    AUTOMATION_CONDITION_OP_GTE: _ClassVar[AutomationConditionOp]
    AUTOMATION_CONDITION_OP_LT: _ClassVar[AutomationConditionOp]
    AUTOMATION_CONDITION_OP_LTE: _ClassVar[AutomationConditionOp]

class AutomationActionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AUTOMATION_ACTION_TYPE_UNSPECIFIED: _ClassVar[AutomationActionType]
    AUTOMATION_ACTION_TYPE_ASSIGN_DEPARTMENT: _ClassVar[AutomationActionType]
    AUTOMATION_ACTION_TYPE_ASSIGN_OPERATOR: _ClassVar[AutomationActionType]
    AUTOMATION_ACTION_TYPE_ADD_TAG: _ClassVar[AutomationActionType]
    AUTOMATION_ACTION_TYPE_SET_PRIORITY: _ClassVar[AutomationActionType]
    AUTOMATION_ACTION_TYPE_RESOLVE: _ClassVar[AutomationActionType]
    AUTOMATION_ACTION_TYPE_SEND_MESSAGE: _ClassVar[AutomationActionType]
    AUTOMATION_ACTION_TYPE_NOTIFY_EMAIL: _ClassVar[AutomationActionType]
    AUTOMATION_ACTION_TYPE_WEBHOOK: _ClassVar[AutomationActionType]
    AUTOMATION_ACTION_TYPE_OPEN_CHAT: _ClassVar[AutomationActionType]
    AUTOMATION_ACTION_TYPE_AI_MESSAGE: _ClassVar[AutomationActionType]
    AUTOMATION_ACTION_TYPE_REMOVE_TAG: _ClassVar[AutomationActionType]
    AUTOMATION_ACTION_TYPE_CREATE_TASK: _ClassVar[AutomationActionType]

class AutomationSender(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AUTOMATION_SENDER_UNSPECIFIED: _ClassVar[AutomationSender]
    AUTOMATION_SENDER_CASE_OPERATOR: _ClassVar[AutomationSender]
    AUTOMATION_SENDER_OPERATOR: _ClassVar[AutomationSender]
AUTOMATION_EVENT_UNSPECIFIED: AutomationEvent
AUTOMATION_EVENT_CASE_CREATED: AutomationEvent
AUTOMATION_EVENT_MESSAGE_CREATED: AutomationEvent
AUTOMATION_EVENT_CASE_UPDATED: AutomationEvent
AUTOMATION_EVENT_VISITOR_BROWSING: AutomationEvent
AUTOMATION_EVENT_CUSTOMER_NO_REPLY: AutomationEvent
AUTOMATION_EVENT_OPERATOR_NO_REPLY: AutomationEvent
AUTOMATION_EVENT_CASE_RESOLVED: AutomationEvent
AUTOMATION_EVENT_CASE_INACTIVE_CLOSED: AutomationEvent
AUTOMATION_CONDITION_FIELD_UNSPECIFIED: AutomationConditionField
AUTOMATION_CONDITION_FIELD_CHANNEL: AutomationConditionField
AUTOMATION_CONDITION_FIELD_CONTENT: AutomationConditionField
AUTOMATION_CONDITION_FIELD_PRIORITY: AutomationConditionField
AUTOMATION_CONDITION_FIELD_STATUS: AutomationConditionField
AUTOMATION_CONDITION_FIELD_DEPARTMENT_ID: AutomationConditionField
AUTOMATION_CONDITION_FIELD_OPERATOR_ID: AutomationConditionField
AUTOMATION_CONDITION_FIELD_BUSINESS_HOURS: AutomationConditionField
AUTOMATION_CONDITION_FIELD_VISITOR_EMAIL: AutomationConditionField
AUTOMATION_CONDITION_FIELD_VISITOR_CITY: AutomationConditionField
AUTOMATION_CONDITION_FIELD_VISITOR_COUNTRY: AutomationConditionField
AUTOMATION_CONDITION_FIELD_VISITOR_PAGE_URL: AutomationConditionField
AUTOMATION_CONDITION_FIELD_VISITOR_PAGE_TITLE: AutomationConditionField
AUTOMATION_CONDITION_FIELD_VISITOR_PAGE_VIEWS: AutomationConditionField
AUTOMATION_CONDITION_FIELD_OPERATORS_ONLINE: AutomationConditionField
AUTOMATION_CONDITION_FIELD_TIME_OF_DAY: AutomationConditionField
AUTOMATION_CONDITION_FIELD_DAY_OF_WEEK: AutomationConditionField
AUTOMATION_CONDITION_FIELD_SECONDS_WAITING: AutomationConditionField
AUTOMATION_CONDITION_FIELD_VISITOR_SECONDS_ON_PAGE: AutomationConditionField
AUTOMATION_CONDITION_FIELD_TAG: AutomationConditionField
AUTOMATION_CONDITION_FIELD_AI_INTENT: AutomationConditionField
AUTOMATION_CONDITION_FIELD_OPEN_DEAL: AutomationConditionField
AUTOMATION_CONDITION_OP_UNSPECIFIED: AutomationConditionOp
AUTOMATION_CONDITION_OP_EQ: AutomationConditionOp
AUTOMATION_CONDITION_OP_NE: AutomationConditionOp
AUTOMATION_CONDITION_OP_CONTAINS: AutomationConditionOp
AUTOMATION_CONDITION_OP_NOT_CONTAINS: AutomationConditionOp
AUTOMATION_CONDITION_OP_STARTS_WITH: AutomationConditionOp
AUTOMATION_CONDITION_OP_IN: AutomationConditionOp
AUTOMATION_CONDITION_OP_GT: AutomationConditionOp
AUTOMATION_CONDITION_OP_GTE: AutomationConditionOp
AUTOMATION_CONDITION_OP_LT: AutomationConditionOp
AUTOMATION_CONDITION_OP_LTE: AutomationConditionOp
AUTOMATION_ACTION_TYPE_UNSPECIFIED: AutomationActionType
AUTOMATION_ACTION_TYPE_ASSIGN_DEPARTMENT: AutomationActionType
AUTOMATION_ACTION_TYPE_ASSIGN_OPERATOR: AutomationActionType
AUTOMATION_ACTION_TYPE_ADD_TAG: AutomationActionType
AUTOMATION_ACTION_TYPE_SET_PRIORITY: AutomationActionType
AUTOMATION_ACTION_TYPE_RESOLVE: AutomationActionType
AUTOMATION_ACTION_TYPE_SEND_MESSAGE: AutomationActionType
AUTOMATION_ACTION_TYPE_NOTIFY_EMAIL: AutomationActionType
AUTOMATION_ACTION_TYPE_WEBHOOK: AutomationActionType
AUTOMATION_ACTION_TYPE_OPEN_CHAT: AutomationActionType
AUTOMATION_ACTION_TYPE_AI_MESSAGE: AutomationActionType
AUTOMATION_ACTION_TYPE_REMOVE_TAG: AutomationActionType
AUTOMATION_ACTION_TYPE_CREATE_TASK: AutomationActionType
AUTOMATION_SENDER_UNSPECIFIED: AutomationSender
AUTOMATION_SENDER_CASE_OPERATOR: AutomationSender
AUTOMATION_SENDER_OPERATOR: AutomationSender

class AutomationCondition(_message.Message):
    __slots__ = ("field", "op", "values")
    FIELD_FIELD_NUMBER: _ClassVar[int]
    OP_FIELD_NUMBER: _ClassVar[int]
    VALUES_FIELD_NUMBER: _ClassVar[int]
    field: AutomationConditionField
    op: AutomationConditionOp
    values: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, field: _Optional[_Union[AutomationConditionField, str]] = ..., op: _Optional[_Union[AutomationConditionOp, str]] = ..., values: _Optional[_Iterable[str]] = ...) -> None: ...

class AutomationAction(_message.Message):
    __slots__ = ("type", "params")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    PARAMS_FIELD_NUMBER: _ClassVar[int]
    type: AutomationActionType
    params: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, type: _Optional[_Union[AutomationActionType, str]] = ..., params: _Optional[_Iterable[str]] = ...) -> None: ...

class AutomationBranch(_message.Message):
    __slots__ = ("label", "description", "actions")
    LABEL_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    ACTIONS_FIELD_NUMBER: _ClassVar[int]
    label: str
    description: str
    actions: _containers.RepeatedCompositeFieldContainer[AutomationAction]
    def __init__(self, label: _Optional[str] = ..., description: _Optional[str] = ..., actions: _Optional[_Iterable[_Union[AutomationAction, _Mapping]]] = ...) -> None: ...

class AutomationRule(_message.Message):
    __slots__ = ("id", "name", "description", "active", "position", "event", "conditions", "match_any", "actions", "run_once", "widget_config_id", "channels", "channel_ids", "department_ids", "delay_seconds", "retry_delays_seconds", "send_window", "agent_id", "ai_takes_over", "sender", "sender_operator_id", "wait_reply_seconds", "reply_branches", "else_actions", "basic_fields")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    EVENT_FIELD_NUMBER: _ClassVar[int]
    CONDITIONS_FIELD_NUMBER: _ClassVar[int]
    MATCH_ANY_FIELD_NUMBER: _ClassVar[int]
    ACTIONS_FIELD_NUMBER: _ClassVar[int]
    RUN_ONCE_FIELD_NUMBER: _ClassVar[int]
    WIDGET_CONFIG_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_IDS_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_IDS_FIELD_NUMBER: _ClassVar[int]
    DELAY_SECONDS_FIELD_NUMBER: _ClassVar[int]
    RETRY_DELAYS_SECONDS_FIELD_NUMBER: _ClassVar[int]
    SEND_WINDOW_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    AI_TAKES_OVER_FIELD_NUMBER: _ClassVar[int]
    SENDER_FIELD_NUMBER: _ClassVar[int]
    SENDER_OPERATOR_ID_FIELD_NUMBER: _ClassVar[int]
    WAIT_REPLY_SECONDS_FIELD_NUMBER: _ClassVar[int]
    REPLY_BRANCHES_FIELD_NUMBER: _ClassVar[int]
    ELSE_ACTIONS_FIELD_NUMBER: _ClassVar[int]
    BASIC_FIELDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    description: str
    active: bool
    position: int
    event: AutomationEvent
    conditions: _containers.RepeatedCompositeFieldContainer[AutomationCondition]
    match_any: bool
    actions: _containers.RepeatedCompositeFieldContainer[AutomationAction]
    run_once: bool
    widget_config_id: str
    channels: _containers.RepeatedScalarFieldContainer[_message_pb2.Channel]
    channel_ids: _containers.RepeatedScalarFieldContainer[str]
    department_ids: _containers.RepeatedScalarFieldContainer[str]
    delay_seconds: int
    retry_delays_seconds: _containers.RepeatedScalarFieldContainer[int]
    send_window: bool
    agent_id: str
    ai_takes_over: bool
    sender: AutomationSender
    sender_operator_id: str
    wait_reply_seconds: int
    reply_branches: _containers.RepeatedCompositeFieldContainer[AutomationBranch]
    else_actions: _containers.RepeatedCompositeFieldContainer[AutomationAction]
    basic_fields: _metadata_pb2.BasicFields
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., active: _Optional[bool] = ..., position: _Optional[int] = ..., event: _Optional[_Union[AutomationEvent, str]] = ..., conditions: _Optional[_Iterable[_Union[AutomationCondition, _Mapping]]] = ..., match_any: _Optional[bool] = ..., actions: _Optional[_Iterable[_Union[AutomationAction, _Mapping]]] = ..., run_once: _Optional[bool] = ..., widget_config_id: _Optional[str] = ..., channels: _Optional[_Iterable[_Union[_message_pb2.Channel, str]]] = ..., channel_ids: _Optional[_Iterable[str]] = ..., department_ids: _Optional[_Iterable[str]] = ..., delay_seconds: _Optional[int] = ..., retry_delays_seconds: _Optional[_Iterable[int]] = ..., send_window: _Optional[bool] = ..., agent_id: _Optional[str] = ..., ai_takes_over: _Optional[bool] = ..., sender: _Optional[_Union[AutomationSender, str]] = ..., sender_operator_id: _Optional[str] = ..., wait_reply_seconds: _Optional[int] = ..., reply_branches: _Optional[_Iterable[_Union[AutomationBranch, _Mapping]]] = ..., else_actions: _Optional[_Iterable[_Union[AutomationAction, _Mapping]]] = ..., basic_fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ...) -> None: ...

class AutomationRun(_message.Message):
    __slots__ = ("id", "rule_id", "rule_name", "case_id", "case_number", "case_title", "event", "channel", "triggered_at", "status", "error", "action_results", "branch")
    ID_FIELD_NUMBER: _ClassVar[int]
    RULE_ID_FIELD_NUMBER: _ClassVar[int]
    RULE_NAME_FIELD_NUMBER: _ClassVar[int]
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    CASE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    CASE_TITLE_FIELD_NUMBER: _ClassVar[int]
    EVENT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    TRIGGERED_AT_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    ACTION_RESULTS_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    id: str
    rule_id: str
    rule_name: str
    case_id: str
    case_number: int
    case_title: str
    event: AutomationEvent
    channel: _message_pb2.Channel
    triggered_at: _timestamp_pb2.Timestamp
    status: str
    error: str
    action_results: _containers.RepeatedCompositeFieldContainer[AutomationActionResult]
    branch: str
    def __init__(self, id: _Optional[str] = ..., rule_id: _Optional[str] = ..., rule_name: _Optional[str] = ..., case_id: _Optional[str] = ..., case_number: _Optional[int] = ..., case_title: _Optional[str] = ..., event: _Optional[_Union[AutomationEvent, str]] = ..., channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., triggered_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., status: _Optional[str] = ..., error: _Optional[str] = ..., action_results: _Optional[_Iterable[_Union[AutomationActionResult, _Mapping]]] = ..., branch: _Optional[str] = ...) -> None: ...

class AutomationActionResult(_message.Message):
    __slots__ = ("type", "status", "error", "detail")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    type: AutomationActionType
    status: str
    error: str
    detail: str
    def __init__(self, type: _Optional[_Union[AutomationActionType, str]] = ..., status: _Optional[str] = ..., error: _Optional[str] = ..., detail: _Optional[str] = ...) -> None: ...

class CreateAutomationRuleRequest(_message.Message):
    __slots__ = ("automation_rule",)
    AUTOMATION_RULE_FIELD_NUMBER: _ClassVar[int]
    automation_rule: AutomationRule
    def __init__(self, automation_rule: _Optional[_Union[AutomationRule, _Mapping]] = ...) -> None: ...

class CreateAutomationRuleResponse(_message.Message):
    __slots__ = ("automation_rule",)
    AUTOMATION_RULE_FIELD_NUMBER: _ClassVar[int]
    automation_rule: AutomationRule
    def __init__(self, automation_rule: _Optional[_Union[AutomationRule, _Mapping]] = ...) -> None: ...

class UpdateAutomationRuleRequest(_message.Message):
    __slots__ = ("id", "automation_rule", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    AUTOMATION_RULE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    automation_rule: AutomationRule
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., automation_rule: _Optional[_Union[AutomationRule, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateAutomationRuleResponse(_message.Message):
    __slots__ = ("automation_rule",)
    AUTOMATION_RULE_FIELD_NUMBER: _ClassVar[int]
    automation_rule: AutomationRule
    def __init__(self, automation_rule: _Optional[_Union[AutomationRule, _Mapping]] = ...) -> None: ...

class DeleteAutomationRuleRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteAutomationRuleResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetAutomationRuleRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetAutomationRuleResponse(_message.Message):
    __slots__ = ("automation_rule",)
    AUTOMATION_RULE_FIELD_NUMBER: _ClassVar[int]
    automation_rule: AutomationRule
    def __init__(self, automation_rule: _Optional[_Union[AutomationRule, _Mapping]] = ...) -> None: ...

class ListAutomationRuleRequest(_message.Message):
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

class ListAutomationRuleResponse(_message.Message):
    __slots__ = ("automationRuleList", "next_page_token")
    AUTOMATIONRULELIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    automationRuleList: _containers.RepeatedCompositeFieldContainer[AutomationRule]
    next_page_token: str
    def __init__(self, automationRuleList: _Optional[_Iterable[_Union[AutomationRule, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class ListAutomationRunsRequest(_message.Message):
    __slots__ = ("rule_id", "case_id", "page_size", "page_token", "filter")
    RULE_ID_FIELD_NUMBER: _ClassVar[int]
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    rule_id: str
    case_id: str
    page_size: int
    page_token: str
    filter: _filter_pb2.Filter
    def __init__(self, rule_id: _Optional[str] = ..., case_id: _Optional[str] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListAutomationRunsResponse(_message.Message):
    __slots__ = ("runs", "next_page_token")
    RUNS_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    runs: _containers.RepeatedCompositeFieldContainer[AutomationRun]
    next_page_token: str
    def __init__(self, runs: _Optional[_Iterable[_Union[AutomationRun, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class GetAutomationStatsRequest(_message.Message):
    __slots__ = ("days",)
    DAYS_FIELD_NUMBER: _ClassVar[int]
    days: int
    def __init__(self, days: _Optional[int] = ...) -> None: ...

class AutomationRuleStats(_message.Message):
    __slots__ = ("rule_id", "total", "failed", "last_run_at", "daily")
    RULE_ID_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    FAILED_FIELD_NUMBER: _ClassVar[int]
    LAST_RUN_AT_FIELD_NUMBER: _ClassVar[int]
    DAILY_FIELD_NUMBER: _ClassVar[int]
    rule_id: str
    total: int
    failed: int
    last_run_at: _timestamp_pb2.Timestamp
    daily: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, rule_id: _Optional[str] = ..., total: _Optional[int] = ..., failed: _Optional[int] = ..., last_run_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., daily: _Optional[_Iterable[int]] = ...) -> None: ...

class GetAutomationStatsResponse(_message.Message):
    __slots__ = ("stats", "days")
    STATS_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    stats: _containers.RepeatedCompositeFieldContainer[AutomationRuleStats]
    days: int
    def __init__(self, stats: _Optional[_Iterable[_Union[AutomationRuleStats, _Mapping]]] = ..., days: _Optional[int] = ...) -> None: ...

class SimulateAutomationRuleRequest(_message.Message):
    __slots__ = ("automation_rule", "case_id", "reply_text")
    AUTOMATION_RULE_FIELD_NUMBER: _ClassVar[int]
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    REPLY_TEXT_FIELD_NUMBER: _ClassVar[int]
    automation_rule: AutomationRule
    case_id: str
    reply_text: str
    def __init__(self, automation_rule: _Optional[_Union[AutomationRule, _Mapping]] = ..., case_id: _Optional[str] = ..., reply_text: _Optional[str] = ...) -> None: ...

class SimulatedCondition(_message.Message):
    __slots__ = ("condition", "matched", "actual")
    CONDITION_FIELD_NUMBER: _ClassVar[int]
    MATCHED_FIELD_NUMBER: _ClassVar[int]
    ACTUAL_FIELD_NUMBER: _ClassVar[int]
    condition: AutomationCondition
    matched: bool
    actual: str
    def __init__(self, condition: _Optional[_Union[AutomationCondition, _Mapping]] = ..., matched: _Optional[bool] = ..., actual: _Optional[str] = ...) -> None: ...

class SimulatedAction(_message.Message):
    __slots__ = ("action", "preview")
    ACTION_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_FIELD_NUMBER: _ClassVar[int]
    action: AutomationAction
    preview: str
    def __init__(self, action: _Optional[_Union[AutomationAction, _Mapping]] = ..., preview: _Optional[str] = ...) -> None: ...

class SimulateAutomationRuleResponse(_message.Message):
    __slots__ = ("case_id", "case_number", "case_title", "channel", "in_scope", "scope_reason", "conditions", "matched", "actions", "branch", "branch_reason", "branch_actions")
    CASE_ID_FIELD_NUMBER: _ClassVar[int]
    CASE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    CASE_TITLE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    IN_SCOPE_FIELD_NUMBER: _ClassVar[int]
    SCOPE_REASON_FIELD_NUMBER: _ClassVar[int]
    CONDITIONS_FIELD_NUMBER: _ClassVar[int]
    MATCHED_FIELD_NUMBER: _ClassVar[int]
    ACTIONS_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    BRANCH_REASON_FIELD_NUMBER: _ClassVar[int]
    BRANCH_ACTIONS_FIELD_NUMBER: _ClassVar[int]
    case_id: str
    case_number: int
    case_title: str
    channel: _message_pb2.Channel
    in_scope: bool
    scope_reason: str
    conditions: _containers.RepeatedCompositeFieldContainer[SimulatedCondition]
    matched: bool
    actions: _containers.RepeatedCompositeFieldContainer[SimulatedAction]
    branch: str
    branch_reason: str
    branch_actions: _containers.RepeatedCompositeFieldContainer[SimulatedAction]
    def __init__(self, case_id: _Optional[str] = ..., case_number: _Optional[int] = ..., case_title: _Optional[str] = ..., channel: _Optional[_Union[_message_pb2.Channel, str]] = ..., in_scope: _Optional[bool] = ..., scope_reason: _Optional[str] = ..., conditions: _Optional[_Iterable[_Union[SimulatedCondition, _Mapping]]] = ..., matched: _Optional[bool] = ..., actions: _Optional[_Iterable[_Union[SimulatedAction, _Mapping]]] = ..., branch: _Optional[str] = ..., branch_reason: _Optional[str] = ..., branch_actions: _Optional[_Iterable[_Union[SimulatedAction, _Mapping]]] = ...) -> None: ...
