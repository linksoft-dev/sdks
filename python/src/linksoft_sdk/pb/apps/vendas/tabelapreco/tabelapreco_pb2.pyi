import datetime

from google.api import annotations_pb2 as _annotations_pb2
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

class Base(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BASE_UNSPECIFIED: _ClassVar[Base]
    BASE_AVISTA: _ClassVar[Base]
    BASE_APRAZO: _ClassVar[Base]
    BASE_ATACADO: _ClassVar[Base]
    BASE_CUSTO: _ClassVar[Base]
    BASE_CUSTO_MEDIO: _ClassVar[Base]
    BASE_TABELA: _ClassVar[Base]

class Arredondamento(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ARREDONDAMENTO_NENHUM: _ClassVar[Arredondamento]
    ARREDONDAMENTO_CENTAVO_90: _ClassVar[Arredondamento]
    ARREDONDAMENTO_CENTAVO_99: _ClassVar[Arredondamento]
    ARREDONDAMENTO_ACIMA_010: _ClassVar[Arredondamento]
    ARREDONDAMENTO_INTEIRO: _ClassVar[Arredondamento]

class Aplicacao(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    APLICACAO_AUTOMATICA: _ClassVar[Aplicacao]
    APLICACAO_MANUAL: _ClassVar[Aplicacao]

class Canal(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CANAL_UNSPECIFIED: _ClassVar[Canal]
    CANAL_PEDIDO: _ClassVar[Canal]
    CANAL_ORCAMENTO: _ClassVar[Canal]
    CANAL_ORDEM_SERVICO: _ClassVar[Canal]

class TipoItem(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIPO_ITEM_UNSPECIFIED: _ClassVar[TipoItem]
    TIPO_ITEM_POR_PRODUTO: _ClassVar[TipoItem]
    TIPO_ITEM_POR_CATEGORIA_PRODUTO: _ClassVar[TipoItem]
    TIPO_ITEM_POR_MARCA: _ClassVar[TipoItem]
SITUACAO_UNSPECIFIED: Situacao
SITUACAO_ATIVO: Situacao
SITUACAO_INATIVO: Situacao
BASE_UNSPECIFIED: Base
BASE_AVISTA: Base
BASE_APRAZO: Base
BASE_ATACADO: Base
BASE_CUSTO: Base
BASE_CUSTO_MEDIO: Base
BASE_TABELA: Base
ARREDONDAMENTO_NENHUM: Arredondamento
ARREDONDAMENTO_CENTAVO_90: Arredondamento
ARREDONDAMENTO_CENTAVO_99: Arredondamento
ARREDONDAMENTO_ACIMA_010: Arredondamento
ARREDONDAMENTO_INTEIRO: Arredondamento
APLICACAO_AUTOMATICA: Aplicacao
APLICACAO_MANUAL: Aplicacao
CANAL_UNSPECIFIED: Canal
CANAL_PEDIDO: Canal
CANAL_ORCAMENTO: Canal
CANAL_ORDEM_SERVICO: Canal
TIPO_ITEM_UNSPECIFIED: TipoItem
TIPO_ITEM_POR_PRODUTO: TipoItem
TIPO_ITEM_POR_CATEGORIA_PRODUTO: TipoItem
TIPO_ITEM_POR_MARCA: TipoItem

class TabelaPreco(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "fields", "nome", "situacao", "situacao_caption", "base", "tabela_base_id", "tabela_base_nome", "ajuste_percentual", "arredondamento", "prioridade", "aplicacao", "clientes", "grupos", "canais", "itens")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_CAPTION_FIELD_NUMBER: _ClassVar[int]
    BASE_FIELD_NUMBER: _ClassVar[int]
    TABELA_BASE_ID_FIELD_NUMBER: _ClassVar[int]
    TABELA_BASE_NOME_FIELD_NUMBER: _ClassVar[int]
    AJUSTE_PERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    ARREDONDAMENTO_FIELD_NUMBER: _ClassVar[int]
    PRIORIDADE_FIELD_NUMBER: _ClassVar[int]
    APLICACAO_FIELD_NUMBER: _ClassVar[int]
    CLIENTES_FIELD_NUMBER: _ClassVar[int]
    GRUPOS_FIELD_NUMBER: _ClassVar[int]
    CANAIS_FIELD_NUMBER: _ClassVar[int]
    ITENS_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    fields: _metadata_pb2.BasicFields
    nome: str
    situacao: Situacao
    situacao_caption: str
    base: Base
    tabela_base_id: str
    tabela_base_nome: str
    ajuste_percentual: float
    arredondamento: Arredondamento
    prioridade: int
    aplicacao: Aplicacao
    clientes: _containers.RepeatedCompositeFieldContainer[Cliente]
    grupos: _containers.RepeatedCompositeFieldContainer[Grupo]
    canais: _containers.RepeatedScalarFieldContainer[Canal]
    itens: _containers.RepeatedCompositeFieldContainer[Item]
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., nome: _Optional[str] = ..., situacao: _Optional[_Union[Situacao, str]] = ..., situacao_caption: _Optional[str] = ..., base: _Optional[_Union[Base, str]] = ..., tabela_base_id: _Optional[str] = ..., tabela_base_nome: _Optional[str] = ..., ajuste_percentual: _Optional[float] = ..., arredondamento: _Optional[_Union[Arredondamento, str]] = ..., prioridade: _Optional[int] = ..., aplicacao: _Optional[_Union[Aplicacao, str]] = ..., clientes: _Optional[_Iterable[_Union[Cliente, _Mapping]]] = ..., grupos: _Optional[_Iterable[_Union[Grupo, _Mapping]]] = ..., canais: _Optional[_Iterable[_Union[Canal, str]]] = ..., itens: _Optional[_Iterable[_Union[Item, _Mapping]]] = ...) -> None: ...

class Cliente(_message.Message):
    __slots__ = ("cliente_id", "cliente_nome")
    CLIENTE_ID_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_NOME_FIELD_NUMBER: _ClassVar[int]
    cliente_id: str
    cliente_nome: str
    def __init__(self, cliente_id: _Optional[str] = ..., cliente_nome: _Optional[str] = ...) -> None: ...

class Grupo(_message.Message):
    __slots__ = ("grupo_id", "grupo_nome")
    GRUPO_ID_FIELD_NUMBER: _ClassVar[int]
    GRUPO_NOME_FIELD_NUMBER: _ClassVar[int]
    grupo_id: str
    grupo_nome: str
    def __init__(self, grupo_id: _Optional[str] = ..., grupo_nome: _Optional[str] = ...) -> None: ...

class Item(_message.Message):
    __slots__ = ("id", "created_at", "updated_at", "user_id", "user_name", "tipo_item", "item_id", "item_nome", "preco", "ajuste_percentual")
    ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    TIPO_ITEM_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_NOME_FIELD_NUMBER: _ClassVar[int]
    PRECO_FIELD_NUMBER: _ClassVar[int]
    AJUSTE_PERCENTUAL_FIELD_NUMBER: _ClassVar[int]
    id: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    tipo_item: TipoItem
    item_id: str
    item_nome: str
    preco: float
    ajuste_percentual: float
    def __init__(self, id: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., tipo_item: _Optional[_Union[TipoItem, str]] = ..., item_id: _Optional[str] = ..., item_nome: _Optional[str] = ..., preco: _Optional[float] = ..., ajuste_percentual: _Optional[float] = ...) -> None: ...

class CreateRequest(_message.Message):
    __slots__ = ("tabela_preco",)
    TABELA_PRECO_FIELD_NUMBER: _ClassVar[int]
    tabela_preco: TabelaPreco
    def __init__(self, tabela_preco: _Optional[_Union[TabelaPreco, _Mapping]] = ...) -> None: ...

class CreateResponse(_message.Message):
    __slots__ = ("tabela_preco",)
    TABELA_PRECO_FIELD_NUMBER: _ClassVar[int]
    tabela_preco: TabelaPreco
    def __init__(self, tabela_preco: _Optional[_Union[TabelaPreco, _Mapping]] = ...) -> None: ...

class UpdateRequest(_message.Message):
    __slots__ = ("id", "tabela_preco", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    TABELA_PRECO_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    tabela_preco: TabelaPreco
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., tabela_preco: _Optional[_Union[TabelaPreco, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateResponse(_message.Message):
    __slots__ = ("tabela_preco",)
    TABELA_PRECO_FIELD_NUMBER: _ClassVar[int]
    tabela_preco: TabelaPreco
    def __init__(self, tabela_preco: _Optional[_Union[TabelaPreco, _Mapping]] = ...) -> None: ...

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
    __slots__ = ("tabela_preco",)
    TABELA_PRECO_FIELD_NUMBER: _ClassVar[int]
    tabela_preco: TabelaPreco
    def __init__(self, tabela_preco: _Optional[_Union[TabelaPreco, _Mapping]] = ...) -> None: ...

class ListRequest(_message.Message):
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

class ListResponse(_message.Message):
    __slots__ = ("tabela_preco_list", "next_page_token")
    TABELA_PRECO_LIST_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    tabela_preco_list: _containers.RepeatedCompositeFieldContainer[TabelaPreco]
    next_page_token: str
    def __init__(self, tabela_preco_list: _Optional[_Iterable[_Union[TabelaPreco, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class ProdutoParaResolver(_message.Message):
    __slots__ = ("produto_id", "categoria_id", "preco_avista", "preco_aprazo", "preco_atacado", "preco_custo", "custo_medio", "marca_id")
    PRODUTO_ID_FIELD_NUMBER: _ClassVar[int]
    CATEGORIA_ID_FIELD_NUMBER: _ClassVar[int]
    PRECO_AVISTA_FIELD_NUMBER: _ClassVar[int]
    PRECO_APRAZO_FIELD_NUMBER: _ClassVar[int]
    PRECO_ATACADO_FIELD_NUMBER: _ClassVar[int]
    PRECO_CUSTO_FIELD_NUMBER: _ClassVar[int]
    CUSTO_MEDIO_FIELD_NUMBER: _ClassVar[int]
    MARCA_ID_FIELD_NUMBER: _ClassVar[int]
    produto_id: str
    categoria_id: str
    preco_avista: float
    preco_aprazo: float
    preco_atacado: float
    preco_custo: float
    custo_medio: float
    marca_id: str
    def __init__(self, produto_id: _Optional[str] = ..., categoria_id: _Optional[str] = ..., preco_avista: _Optional[float] = ..., preco_aprazo: _Optional[float] = ..., preco_atacado: _Optional[float] = ..., preco_custo: _Optional[float] = ..., custo_medio: _Optional[float] = ..., marca_id: _Optional[str] = ...) -> None: ...

class ResolvePrecosRequest(_message.Message):
    __slots__ = ("tabela_id", "tabela", "produtos", "cliente_id", "canal")
    TABELA_ID_FIELD_NUMBER: _ClassVar[int]
    TABELA_FIELD_NUMBER: _ClassVar[int]
    PRODUTOS_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_ID_FIELD_NUMBER: _ClassVar[int]
    CANAL_FIELD_NUMBER: _ClassVar[int]
    tabela_id: str
    tabela: TabelaPreco
    produtos: _containers.RepeatedCompositeFieldContainer[ProdutoParaResolver]
    cliente_id: str
    canal: Canal
    def __init__(self, tabela_id: _Optional[str] = ..., tabela: _Optional[_Union[TabelaPreco, _Mapping]] = ..., produtos: _Optional[_Iterable[_Union[ProdutoParaResolver, _Mapping]]] = ..., cliente_id: _Optional[str] = ..., canal: _Optional[_Union[Canal, str]] = ...) -> None: ...

class PrecoResolvido(_message.Message):
    __slots__ = ("produto_id", "preco", "preco_base", "margem")
    PRODUTO_ID_FIELD_NUMBER: _ClassVar[int]
    PRECO_FIELD_NUMBER: _ClassVar[int]
    PRECO_BASE_FIELD_NUMBER: _ClassVar[int]
    MARGEM_FIELD_NUMBER: _ClassVar[int]
    produto_id: str
    preco: float
    preco_base: float
    margem: float
    def __init__(self, produto_id: _Optional[str] = ..., preco: _Optional[float] = ..., preco_base: _Optional[float] = ..., margem: _Optional[float] = ...) -> None: ...

class ResolvePrecosResponse(_message.Message):
    __slots__ = ("precos",)
    PRECOS_FIELD_NUMBER: _ClassVar[int]
    precos: _containers.RepeatedCompositeFieldContainer[PrecoResolvido]
    def __init__(self, precos: _Optional[_Iterable[_Union[PrecoResolvido, _Mapping]]] = ...) -> None: ...

class GetTabelaDoClienteRequest(_message.Message):
    __slots__ = ("cliente_id", "canal")
    CLIENTE_ID_FIELD_NUMBER: _ClassVar[int]
    CANAL_FIELD_NUMBER: _ClassVar[int]
    cliente_id: str
    canal: Canal
    def __init__(self, cliente_id: _Optional[str] = ..., canal: _Optional[_Union[Canal, str]] = ...) -> None: ...

class GetTabelaDoClienteResponse(_message.Message):
    __slots__ = ("tabela_id", "tabela_nome")
    TABELA_ID_FIELD_NUMBER: _ClassVar[int]
    TABELA_NOME_FIELD_NUMBER: _ClassVar[int]
    tabela_id: str
    tabela_nome: str
    def __init__(self, tabela_id: _Optional[str] = ..., tabela_nome: _Optional[str] = ...) -> None: ...
