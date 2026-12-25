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

class Situacao(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_UNSPECIFIED: _ClassVar[Situacao]
    SITUACAO_ATIVO: _ClassVar[Situacao]
    SITUACAO_INATIVO: _ClassVar[Situacao]

class Destinatario(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DESTINATARIO_UNSPECIFIED: _ClassVar[Destinatario]
    DESTINATARIO_TODOS: _ClassVar[Destinatario]
    DESTINATARIO_VENDEDOR: _ClassVar[Destinatario]
SITUACAO_UNSPECIFIED: Situacao
SITUACAO_ATIVO: Situacao
SITUACAO_INATIVO: Situacao
DESTINATARIO_UNSPECIFIED: Destinatario
DESTINATARIO_TODOS: Destinatario
DESTINATARIO_VENDEDOR: Destinatario

class InactivityRule(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "fields", "name", "situacao", "dias", "filtro_cliente", "filtro_venda", "destinatario", "avisa_cliente")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    DIAS_FIELD_NUMBER: _ClassVar[int]
    FILTRO_CLIENTE_FIELD_NUMBER: _ClassVar[int]
    FILTRO_VENDA_FIELD_NUMBER: _ClassVar[int]
    DESTINATARIO_FIELD_NUMBER: _ClassVar[int]
    AVISA_CLIENTE_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    fields: _metadata_pb2.BasicFields
    name: str
    situacao: Situacao
    dias: int
    filtro_cliente: _filter_pb2.Filter
    filtro_venda: _filter_pb2.Filter
    destinatario: Destinatario
    avisa_cliente: bool
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., name: _Optional[str] = ..., situacao: _Optional[_Union[Situacao, str]] = ..., dias: _Optional[int] = ..., filtro_cliente: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., filtro_venda: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., destinatario: _Optional[_Union[Destinatario, str]] = ..., avisa_cliente: _Optional[bool] = ...) -> None: ...

class InactivityNotice(_message.Message):
    __slots__ = ("id", "created_at", "rule_id", "rule_name", "pessoa_id", "pessoa_nome", "pedido_id", "pedido_numero", "pedido_tipo", "ultima_venda", "dias", "canal_cliente", "falha_cliente")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    RULE_ID_FIELD_NUMBER: _ClassVar[int]
    RULE_NAME_FIELD_NUMBER: _ClassVar[int]
    PESSOA_ID_FIELD_NUMBER: _ClassVar[int]
    PESSOA_NOME_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_ID_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_NUMERO_FIELD_NUMBER: _ClassVar[int]
    PEDIDO_TIPO_FIELD_NUMBER: _ClassVar[int]
    ULTIMA_VENDA_FIELD_NUMBER: _ClassVar[int]
    DIAS_FIELD_NUMBER: _ClassVar[int]
    CANAL_CLIENTE_FIELD_NUMBER: _ClassVar[int]
    FALHA_CLIENTE_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    rule_id: str
    rule_name: str
    pessoa_id: str
    pessoa_nome: str
    pedido_id: str
    pedido_numero: int
    pedido_tipo: str
    ultima_venda: _timestamp_pb2.Timestamp
    dias: int
    canal_cliente: str
    falha_cliente: str
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., rule_id: _Optional[str] = ..., rule_name: _Optional[str] = ..., pessoa_id: _Optional[str] = ..., pessoa_nome: _Optional[str] = ..., pedido_id: _Optional[str] = ..., pedido_numero: _Optional[int] = ..., pedido_tipo: _Optional[str] = ..., ultima_venda: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., dias: _Optional[int] = ..., canal_cliente: _Optional[str] = ..., falha_cliente: _Optional[str] = ...) -> None: ...

class CreateInactivityRuleRequest(_message.Message):
    __slots__ = ("inactivity_rule",)
    INACTIVITY_RULE_FIELD_NUMBER: _ClassVar[int]
    inactivity_rule: InactivityRule
    def __init__(self, inactivity_rule: _Optional[_Union[InactivityRule, _Mapping]] = ...) -> None: ...

class CreateInactivityRuleResponse(_message.Message):
    __slots__ = ("inactivity_rule",)
    INACTIVITY_RULE_FIELD_NUMBER: _ClassVar[int]
    inactivity_rule: InactivityRule
    def __init__(self, inactivity_rule: _Optional[_Union[InactivityRule, _Mapping]] = ...) -> None: ...

class UpdateInactivityRuleRequest(_message.Message):
    __slots__ = ("id", "inactivity_rule", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    INACTIVITY_RULE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    inactivity_rule: InactivityRule
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., inactivity_rule: _Optional[_Union[InactivityRule, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateInactivityRuleResponse(_message.Message):
    __slots__ = ("inactivity_rule",)
    INACTIVITY_RULE_FIELD_NUMBER: _ClassVar[int]
    inactivity_rule: InactivityRule
    def __init__(self, inactivity_rule: _Optional[_Union[InactivityRule, _Mapping]] = ...) -> None: ...

class DeleteInactivityRuleRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteInactivityRuleResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetInactivityRuleRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetInactivityRuleResponse(_message.Message):
    __slots__ = ("inactivity_rule",)
    INACTIVITY_RULE_FIELD_NUMBER: _ClassVar[int]
    inactivity_rule: InactivityRule
    def __init__(self, inactivity_rule: _Optional[_Union[InactivityRule, _Mapping]] = ...) -> None: ...

class ListInactivityRuleRequest(_message.Message):
    __slots__ = ("ids", "name", "inactivity_rule", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    INACTIVITY_RULE_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    name: str
    inactivity_rule: InactivityRule
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., name: _Optional[str] = ..., inactivity_rule: _Optional[_Union[InactivityRule, _Mapping]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListInactivityRuleResponse(_message.Message):
    __slots__ = ("inactivity_rule_list",)
    INACTIVITY_RULE_LIST_FIELD_NUMBER: _ClassVar[int]
    inactivity_rule_list: _containers.RepeatedCompositeFieldContainer[InactivityRule]
    def __init__(self, inactivity_rule_list: _Optional[_Iterable[_Union[InactivityRule, _Mapping]]] = ...) -> None: ...

class ListInactivityNoticeRequest(_message.Message):
    __slots__ = ("rule_id", "filter")
    RULE_ID_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    rule_id: str
    filter: _filter_pb2.Filter
    def __init__(self, rule_id: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListInactivityNoticeResponse(_message.Message):
    __slots__ = ("notices",)
    NOTICES_FIELD_NUMBER: _ClassVar[int]
    notices: _containers.RepeatedCompositeFieldContainer[InactivityNotice]
    def __init__(self, notices: _Optional[_Iterable[_Union[InactivityNotice, _Mapping]]] = ...) -> None: ...
