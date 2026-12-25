import datetime

from google.api import annotations_pb2 as _annotations_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf import struct_pb2 as _struct_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Etiqueta(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "registro_padrao", "nome", "disponivel", "descricao", "modulo", "tipo_impressora", "foto_preview", "template", "colunas", "dados_teste", "fields")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    REGISTRO_PADRAO_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    DISPONIVEL_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    MODULO_FIELD_NUMBER: _ClassVar[int]
    TIPO_IMPRESSORA_FIELD_NUMBER: _ClassVar[int]
    FOTO_PREVIEW_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    COLUNAS_FIELD_NUMBER: _ClassVar[int]
    DADOS_TESTE_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    registro_padrao: bool
    nome: str
    disponivel: bool
    descricao: str
    modulo: str
    tipo_impressora: str
    foto_preview: str
    template: str
    colunas: int
    dados_teste: str
    fields: _metadata_pb2.BasicFields
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., registro_padrao: _Optional[bool] = ..., nome: _Optional[str] = ..., disponivel: _Optional[bool] = ..., descricao: _Optional[str] = ..., modulo: _Optional[str] = ..., tipo_impressora: _Optional[str] = ..., foto_preview: _Optional[str] = ..., template: _Optional[str] = ..., colunas: _Optional[int] = ..., dados_teste: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ...) -> None: ...

class CreateRequest(_message.Message):
    __slots__ = ("etiqueta",)
    ETIQUETA_FIELD_NUMBER: _ClassVar[int]
    etiqueta: Etiqueta
    def __init__(self, etiqueta: _Optional[_Union[Etiqueta, _Mapping]] = ...) -> None: ...

class CreateResponse(_message.Message):
    __slots__ = ("etiqueta",)
    ETIQUETA_FIELD_NUMBER: _ClassVar[int]
    etiqueta: Etiqueta
    def __init__(self, etiqueta: _Optional[_Union[Etiqueta, _Mapping]] = ...) -> None: ...

class UpdateRequest(_message.Message):
    __slots__ = ("id", "etiqueta", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    ETIQUETA_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    etiqueta: Etiqueta
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., etiqueta: _Optional[_Union[Etiqueta, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateResponse(_message.Message):
    __slots__ = ("etiqueta",)
    ETIQUETA_FIELD_NUMBER: _ClassVar[int]
    etiqueta: Etiqueta
    def __init__(self, etiqueta: _Optional[_Union[Etiqueta, _Mapping]] = ...) -> None: ...

class DeleteRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetResponse(_message.Message):
    __slots__ = ("etiqueta",)
    ETIQUETA_FIELD_NUMBER: _ClassVar[int]
    etiqueta: Etiqueta
    def __init__(self, etiqueta: _Optional[_Union[Etiqueta, _Mapping]] = ...) -> None: ...

class ListRequest(_message.Message):
    __slots__ = ("ids", "page_size", "page_token", "filter", "modulo")
    IDS_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    MODULO_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    page_size: int
    page_token: str
    filter: _filter_pb2.Filter
    modulo: str
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., modulo: _Optional[str] = ...) -> None: ...

class ListResponse(_message.Message):
    __slots__ = ("etiqueta_list", "next_page_token")
    ETIQUETA_LIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    etiqueta_list: _containers.RepeatedCompositeFieldContainer[Etiqueta]
    next_page_token: str
    def __init__(self, etiqueta_list: _Optional[_Iterable[_Union[Etiqueta, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class GeraRequest(_message.Message):
    __slots__ = ("modelo", "template", "colunas", "data")
    MODELO_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    COLUNAS_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    modelo: str
    template: str
    colunas: int
    data: _containers.RepeatedCompositeFieldContainer[_struct_pb2.Struct]
    def __init__(self, modelo: _Optional[str] = ..., template: _Optional[str] = ..., colunas: _Optional[int] = ..., data: _Optional[_Iterable[_Union[_struct_pb2.Struct, _Mapping]]] = ...) -> None: ...

class GeraResponse(_message.Message):
    __slots__ = ("html", "drawing")
    HTML_FIELD_NUMBER: _ClassVar[int]
    DRAWING_FIELD_NUMBER: _ClassVar[int]
    html: str
    drawing: LabelDrawing
    def __init__(self, html: _Optional[str] = ..., drawing: _Optional[_Union[LabelDrawing, _Mapping]] = ...) -> None: ...

class LabelDrawing(_message.Message):
    __slots__ = ("width", "height", "labels", "elements", "warnings", "bottom_origin")
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    LABELS_FIELD_NUMBER: _ClassVar[int]
    ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    WARNINGS_FIELD_NUMBER: _ClassVar[int]
    BOTTOM_ORIGIN_FIELD_NUMBER: _ClassVar[int]
    width: float
    height: float
    labels: _containers.RepeatedCompositeFieldContainer[LabelBox]
    elements: _containers.RepeatedCompositeFieldContainer[LabelElement]
    warnings: _containers.RepeatedScalarFieldContainer[str]
    bottom_origin: bool
    def __init__(self, width: _Optional[float] = ..., height: _Optional[float] = ..., labels: _Optional[_Iterable[_Union[LabelBox, _Mapping]]] = ..., elements: _Optional[_Iterable[_Union[LabelElement, _Mapping]]] = ..., warnings: _Optional[_Iterable[str]] = ..., bottom_origin: _Optional[bool] = ...) -> None: ...

class LabelBox(_message.Message):
    __slots__ = ("x", "y", "width", "height")
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    x: float
    y: float
    width: float
    height: float
    def __init__(self, x: _Optional[float] = ..., y: _Optional[float] = ..., width: _Optional[float] = ..., height: _Optional[float] = ...) -> None: ...

class LabelElement(_message.Message):
    __slots__ = ("field", "x", "y", "width", "height", "rotation", "text", "bars", "bar_height")
    FIELD_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    ROTATION_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    BARS_FIELD_NUMBER: _ClassVar[int]
    BAR_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    field: str
    x: float
    y: float
    width: float
    height: float
    rotation: int
    text: str
    bars: _containers.RepeatedScalarFieldContainer[float]
    bar_height: float
    def __init__(self, field: _Optional[str] = ..., x: _Optional[float] = ..., y: _Optional[float] = ..., width: _Optional[float] = ..., height: _Optional[float] = ..., rotation: _Optional[int] = ..., text: _Optional[str] = ..., bars: _Optional[_Iterable[float]] = ..., bar_height: _Optional[float] = ...) -> None: ...

class EditWithAiRequest(_message.Message):
    __slots__ = ("template", "instruction", "image", "mime_type", "data", "printer_language", "ai_integration_id")
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    INSTRUCTION_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    PRINTER_LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    AI_INTEGRATION_ID_FIELD_NUMBER: _ClassVar[int]
    template: str
    instruction: str
    image: bytes
    mime_type: str
    data: str
    printer_language: str
    ai_integration_id: str
    def __init__(self, template: _Optional[str] = ..., instruction: _Optional[str] = ..., image: _Optional[bytes] = ..., mime_type: _Optional[str] = ..., data: _Optional[str] = ..., printer_language: _Optional[str] = ..., ai_integration_id: _Optional[str] = ...) -> None: ...

class EditWithAiResponse(_message.Message):
    __slots__ = ("template", "summary")
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    template: str
    summary: str
    def __init__(self, template: _Optional[str] = ..., summary: _Optional[str] = ...) -> None: ...
