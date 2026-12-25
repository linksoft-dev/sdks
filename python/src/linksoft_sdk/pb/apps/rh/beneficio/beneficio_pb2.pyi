import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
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

class TipoBeneficio(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIPO_BENEFICIO_UNSPECIFIED: _ClassVar[TipoBeneficio]
    TIPO_BENEFICIO_VALE_TRANSPORTE: _ClassVar[TipoBeneficio]
    TIPO_BENEFICIO_VALE_REFEICAO: _ClassVar[TipoBeneficio]
    TIPO_BENEFICIO_VALE_ALIMENTACAO: _ClassVar[TipoBeneficio]
    TIPO_BENEFICIO_PLANO_SAUDE: _ClassVar[TipoBeneficio]
    TIPO_BENEFICIO_PLANO_ODONTOLOGICO: _ClassVar[TipoBeneficio]
    TIPO_BENEFICIO_SEGURO_VIDA: _ClassVar[TipoBeneficio]
    TIPO_BENEFICIO_AUXILIO: _ClassVar[TipoBeneficio]
    TIPO_BENEFICIO_OUTRO: _ClassVar[TipoBeneficio]

class FormaValorBeneficio(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FORMA_VALOR_BENEFICIO_UNSPECIFIED: _ClassVar[FormaValorBeneficio]
    FORMA_VALOR_BENEFICIO_MENSAL: _ClassVar[FormaValorBeneficio]
    FORMA_VALOR_BENEFICIO_POR_DIA: _ClassVar[FormaValorBeneficio]

class DescontoBeneficio(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DESCONTO_BENEFICIO_UNSPECIFIED: _ClassVar[DescontoBeneficio]
    DESCONTO_BENEFICIO_NENHUM: _ClassVar[DescontoBeneficio]
    DESCONTO_BENEFICIO_VALOR: _ClassVar[DescontoBeneficio]
    DESCONTO_BENEFICIO_PERCENTUAL_SALARIO: _ClassVar[DescontoBeneficio]
    DESCONTO_BENEFICIO_PERCENTUAL_BENEFICIO: _ClassVar[DescontoBeneficio]
TIPO_BENEFICIO_UNSPECIFIED: TipoBeneficio
TIPO_BENEFICIO_VALE_TRANSPORTE: TipoBeneficio
TIPO_BENEFICIO_VALE_REFEICAO: TipoBeneficio
TIPO_BENEFICIO_VALE_ALIMENTACAO: TipoBeneficio
TIPO_BENEFICIO_PLANO_SAUDE: TipoBeneficio
TIPO_BENEFICIO_PLANO_ODONTOLOGICO: TipoBeneficio
TIPO_BENEFICIO_SEGURO_VIDA: TipoBeneficio
TIPO_BENEFICIO_AUXILIO: TipoBeneficio
TIPO_BENEFICIO_OUTRO: TipoBeneficio
FORMA_VALOR_BENEFICIO_UNSPECIFIED: FormaValorBeneficio
FORMA_VALOR_BENEFICIO_MENSAL: FormaValorBeneficio
FORMA_VALOR_BENEFICIO_POR_DIA: FormaValorBeneficio
DESCONTO_BENEFICIO_UNSPECIFIED: DescontoBeneficio
DESCONTO_BENEFICIO_NENHUM: DescontoBeneficio
DESCONTO_BENEFICIO_VALOR: DescontoBeneficio
DESCONTO_BENEFICIO_PERCENTUAL_SALARIO: DescontoBeneficio
DESCONTO_BENEFICIO_PERCENTUAL_BENEFICIO: DescontoBeneficio

class Beneficio(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "fields", "nome", "tipo", "forma_valor", "valor", "desconto_tipo", "desconto", "descricao", "ativo")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    FORMA_VALOR_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    DESCONTO_TIPO_FIELD_NUMBER: _ClassVar[int]
    DESCONTO_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    ATIVO_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    fields: _metadata_pb2.BasicFields
    nome: str
    tipo: TipoBeneficio
    forma_valor: FormaValorBeneficio
    valor: float
    desconto_tipo: DescontoBeneficio
    desconto: float
    descricao: str
    ativo: bool
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., nome: _Optional[str] = ..., tipo: _Optional[_Union[TipoBeneficio, str]] = ..., forma_valor: _Optional[_Union[FormaValorBeneficio, str]] = ..., valor: _Optional[float] = ..., desconto_tipo: _Optional[_Union[DescontoBeneficio, str]] = ..., desconto: _Optional[float] = ..., descricao: _Optional[str] = ..., ativo: _Optional[bool] = ...) -> None: ...

class CreateBeneficioRequest(_message.Message):
    __slots__ = ("beneficio",)
    BENEFICIO_FIELD_NUMBER: _ClassVar[int]
    beneficio: Beneficio
    def __init__(self, beneficio: _Optional[_Union[Beneficio, _Mapping]] = ...) -> None: ...

class CreateBeneficioResponse(_message.Message):
    __slots__ = ("beneficio",)
    BENEFICIO_FIELD_NUMBER: _ClassVar[int]
    beneficio: Beneficio
    def __init__(self, beneficio: _Optional[_Union[Beneficio, _Mapping]] = ...) -> None: ...

class UpdateBeneficioRequest(_message.Message):
    __slots__ = ("id", "beneficio", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    BENEFICIO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    beneficio: Beneficio
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., beneficio: _Optional[_Union[Beneficio, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateBeneficioResponse(_message.Message):
    __slots__ = ("beneficio",)
    BENEFICIO_FIELD_NUMBER: _ClassVar[int]
    beneficio: Beneficio
    def __init__(self, beneficio: _Optional[_Union[Beneficio, _Mapping]] = ...) -> None: ...

class DeleteBeneficioRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteBeneficioResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetBeneficioRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetBeneficioResponse(_message.Message):
    __slots__ = ("beneficio",)
    BENEFICIO_FIELD_NUMBER: _ClassVar[int]
    beneficio: Beneficio
    def __init__(self, beneficio: _Optional[_Union[Beneficio, _Mapping]] = ...) -> None: ...

class ListBeneficioRequest(_message.Message):
    __slots__ = ("ids", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListBeneficioResponse(_message.Message):
    __slots__ = ("beneficio_list",)
    BENEFICIO_LIST_FIELD_NUMBER: _ClassVar[int]
    beneficio_list: _containers.RepeatedCompositeFieldContainer[Beneficio]
    def __init__(self, beneficio_list: _Optional[_Iterable[_Union[Beneficio, _Mapping]]] = ...) -> None: ...
