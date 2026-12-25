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

class StatusCustodia(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    STATUS_CUSTODIA_UNSPECIFIED: _ClassVar[StatusCustodia]
    STATUS_CUSTODIA_EM_USO: _ClassVar[StatusCustodia]
    STATUS_CUSTODIA_DEVOLVIDO: _ClassVar[StatusCustodia]
    STATUS_CUSTODIA_PERDIDO: _ClassVar[StatusCustodia]
    STATUS_CUSTODIA_DANIFICADO: _ClassVar[StatusCustodia]

class TipoSubstituicaoCustodia(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIPO_SUBSTITUICAO_CUSTODIA_UNSPECIFIED: _ClassVar[TipoSubstituicaoCustodia]
    TIPO_SUBSTITUICAO_CUSTODIA_DEVOLVIDO: _ClassVar[TipoSubstituicaoCustodia]
    TIPO_SUBSTITUICAO_CUSTODIA_DANIFICADO: _ClassVar[TipoSubstituicaoCustodia]
    TIPO_SUBSTITUICAO_CUSTODIA_PERDIDO: _ClassVar[TipoSubstituicaoCustodia]

class TipoTermoCustodia(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIPO_TERMO_CUSTODIA_UNSPECIFIED: _ClassVar[TipoTermoCustodia]
    TIPO_TERMO_CUSTODIA_COMODATO: _ClassVar[TipoTermoCustodia]
    TIPO_TERMO_CUSTODIA_DEVOLUCAO: _ClassVar[TipoTermoCustodia]
    TIPO_TERMO_CUSTODIA_PERDA: _ClassVar[TipoTermoCustodia]
STATUS_CUSTODIA_UNSPECIFIED: StatusCustodia
STATUS_CUSTODIA_EM_USO: StatusCustodia
STATUS_CUSTODIA_DEVOLVIDO: StatusCustodia
STATUS_CUSTODIA_PERDIDO: StatusCustodia
STATUS_CUSTODIA_DANIFICADO: StatusCustodia
TIPO_SUBSTITUICAO_CUSTODIA_UNSPECIFIED: TipoSubstituicaoCustodia
TIPO_SUBSTITUICAO_CUSTODIA_DEVOLVIDO: TipoSubstituicaoCustodia
TIPO_SUBSTITUICAO_CUSTODIA_DANIFICADO: TipoSubstituicaoCustodia
TIPO_SUBSTITUICAO_CUSTODIA_PERDIDO: TipoSubstituicaoCustodia
TIPO_TERMO_CUSTODIA_UNSPECIFIED: TipoTermoCustodia
TIPO_TERMO_CUSTODIA_COMODATO: TipoTermoCustodia
TIPO_TERMO_CUSTODIA_DEVOLUCAO: TipoTermoCustodia
TIPO_TERMO_CUSTODIA_PERDA: TipoTermoCustodia

class Custodia(_message.Message):
    __slots__ = ("id", "fields", "numero", "serial_id", "serial_number", "item_id", "quantidade", "valor_reposicao", "produto_id", "produto_nome", "cliente_id", "cliente_nome", "cliente_cpf_cnpj", "cliente_ie", "cliente_telefone", "cliente_email", "cliente_end_cep", "cliente_end_endereco", "cliente_end_numero", "cliente_end_complemento", "cliente_end_bairro", "cliente_end_cidade", "cliente_end_cidade_codigo", "cliente_end_uf", "contrato_id", "contrato_numero", "contrato_numero_externo", "origem_tipo", "status", "data_saida", "data_devolucao", "condicao_devolucao", "motivo_baixa", "valor_cobrado_reposicao", "contas_receber_id", "nf_remessa_id", "nf_remessa_chave", "nf_retorno_id", "nf_retorno_chave", "obs")
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    SERIAL_ID_FIELD_NUMBER: _ClassVar[int]
    SERIAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTIDADE_FIELD_NUMBER: _ClassVar[int]
    VALOR_REPOSICAO_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_NOME_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_ID_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_NOME_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_IE_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_TELEFONE_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_EMAIL_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_END_CEP_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_END_ENDERECO_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_END_NUMERO_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_END_COMPLEMENTO_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_END_BAIRRO_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_END_CIDADE_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_END_CIDADE_CODIGO_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_END_UF_FIELD_NUMBER: _ClassVar[int]
    CONTRATO_ID_FIELD_NUMBER: _ClassVar[int]
    CONTRATO_NUMERO_FIELD_NUMBER: _ClassVar[int]
    CONTRATO_NUMERO_EXTERNO_FIELD_NUMBER: _ClassVar[int]
    ORIGEM_TIPO_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    DATA_SAIDA_FIELD_NUMBER: _ClassVar[int]
    DATA_DEVOLUCAO_FIELD_NUMBER: _ClassVar[int]
    CONDICAO_DEVOLUCAO_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_BAIXA_FIELD_NUMBER: _ClassVar[int]
    VALOR_COBRADO_REPOSICAO_FIELD_NUMBER: _ClassVar[int]
    CONTAS_RECEBER_ID_FIELD_NUMBER: _ClassVar[int]
    NF_REMESSA_ID_FIELD_NUMBER: _ClassVar[int]
    NF_REMESSA_CHAVE_FIELD_NUMBER: _ClassVar[int]
    NF_RETORNO_ID_FIELD_NUMBER: _ClassVar[int]
    NF_RETORNO_CHAVE_FIELD_NUMBER: _ClassVar[int]
    OBS_FIELD_NUMBER: _ClassVar[int]
    id: str
    fields: _metadata_pb2.BasicFields
    numero: int
    serial_id: str
    serial_number: str
    item_id: str
    quantidade: float
    valor_reposicao: float
    produto_id: str
    produto_nome: str
    cliente_id: str
    cliente_nome: str
    cliente_cpf_cnpj: str
    cliente_ie: str
    cliente_telefone: str
    cliente_email: str
    cliente_end_cep: str
    cliente_end_endereco: str
    cliente_end_numero: str
    cliente_end_complemento: str
    cliente_end_bairro: str
    cliente_end_cidade: str
    cliente_end_cidade_codigo: str
    cliente_end_uf: str
    contrato_id: str
    contrato_numero: int
    contrato_numero_externo: str
    origem_tipo: str
    status: StatusCustodia
    data_saida: _timestamp_pb2.Timestamp
    data_devolucao: _timestamp_pb2.Timestamp
    condicao_devolucao: str
    motivo_baixa: str
    valor_cobrado_reposicao: float
    contas_receber_id: str
    nf_remessa_id: str
    nf_remessa_chave: str
    nf_retorno_id: str
    nf_retorno_chave: str
    obs: str
    def __init__(self, id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., numero: _Optional[int] = ..., serial_id: _Optional[str] = ..., serial_number: _Optional[str] = ..., item_id: _Optional[str] = ..., quantidade: _Optional[float] = ..., valor_reposicao: _Optional[float] = ..., produto_id: _Optional[str] = ..., produto_nome: _Optional[str] = ..., cliente_id: _Optional[str] = ..., cliente_nome: _Optional[str] = ..., cliente_cpf_cnpj: _Optional[str] = ..., cliente_ie: _Optional[str] = ..., cliente_telefone: _Optional[str] = ..., cliente_email: _Optional[str] = ..., cliente_end_cep: _Optional[str] = ..., cliente_end_endereco: _Optional[str] = ..., cliente_end_numero: _Optional[str] = ..., cliente_end_complemento: _Optional[str] = ..., cliente_end_bairro: _Optional[str] = ..., cliente_end_cidade: _Optional[str] = ..., cliente_end_cidade_codigo: _Optional[str] = ..., cliente_end_uf: _Optional[str] = ..., contrato_id: _Optional[str] = ..., contrato_numero: _Optional[int] = ..., contrato_numero_externo: _Optional[str] = ..., origem_tipo: _Optional[str] = ..., status: _Optional[_Union[StatusCustodia, str]] = ..., data_saida: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., data_devolucao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., condicao_devolucao: _Optional[str] = ..., motivo_baixa: _Optional[str] = ..., valor_cobrado_reposicao: _Optional[float] = ..., contas_receber_id: _Optional[str] = ..., nf_remessa_id: _Optional[str] = ..., nf_remessa_chave: _Optional[str] = ..., nf_retorno_id: _Optional[str] = ..., nf_retorno_chave: _Optional[str] = ..., obs: _Optional[str] = ...) -> None: ...

class CreateCustodiaRequest(_message.Message):
    __slots__ = ("custodia",)
    CUSTODIA_FIELD_NUMBER: _ClassVar[int]
    custodia: Custodia
    def __init__(self, custodia: _Optional[_Union[Custodia, _Mapping]] = ...) -> None: ...

class CreateCustodiaResponse(_message.Message):
    __slots__ = ("custodia",)
    CUSTODIA_FIELD_NUMBER: _ClassVar[int]
    custodia: Custodia
    def __init__(self, custodia: _Optional[_Union[Custodia, _Mapping]] = ...) -> None: ...

class UpdateCustodiaRequest(_message.Message):
    __slots__ = ("id", "custodia", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    CUSTODIA_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    custodia: Custodia
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., custodia: _Optional[_Union[Custodia, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateCustodiaResponse(_message.Message):
    __slots__ = ("custodia",)
    CUSTODIA_FIELD_NUMBER: _ClassVar[int]
    custodia: Custodia
    def __init__(self, custodia: _Optional[_Union[Custodia, _Mapping]] = ...) -> None: ...

class DeleteCustodiaRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteCustodiaResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetCustodiaRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetCustodiaResponse(_message.Message):
    __slots__ = ("custodia",)
    CUSTODIA_FIELD_NUMBER: _ClassVar[int]
    custodia: Custodia
    def __init__(self, custodia: _Optional[_Union[Custodia, _Mapping]] = ...) -> None: ...

class ListCustodiaRequest(_message.Message):
    __slots__ = ("filter", "ids", "status", "cliente_id", "contrato_id", "serial_id", "serial_number")
    FILTER_FIELD_NUMBER: _ClassVar[int]
    IDS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_ID_FIELD_NUMBER: _ClassVar[int]
    CONTRATO_ID_FIELD_NUMBER: _ClassVar[int]
    SERIAL_ID_FIELD_NUMBER: _ClassVar[int]
    SERIAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
    filter: _filter_pb2.Filter
    ids: _containers.RepeatedScalarFieldContainer[str]
    status: _containers.RepeatedScalarFieldContainer[StatusCustodia]
    cliente_id: str
    contrato_id: str
    serial_id: str
    serial_number: str
    def __init__(self, filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ..., ids: _Optional[_Iterable[str]] = ..., status: _Optional[_Iterable[_Union[StatusCustodia, str]]] = ..., cliente_id: _Optional[str] = ..., contrato_id: _Optional[str] = ..., serial_id: _Optional[str] = ..., serial_number: _Optional[str] = ...) -> None: ...

class ListCustodiaResponse(_message.Message):
    __slots__ = ("custodiaList",)
    CUSTODIALIST_FIELD_NUMBER: _ClassVar[int]
    custodiaList: _containers.RepeatedCompositeFieldContainer[Custodia]
    def __init__(self, custodiaList: _Optional[_Iterable[_Union[Custodia, _Mapping]]] = ...) -> None: ...

class DevolverRequest(_message.Message):
    __slots__ = ("id", "obs", "condicao_devolucao")
    ID_FIELD_NUMBER: _ClassVar[int]
    OBS_FIELD_NUMBER: _ClassVar[int]
    CONDICAO_DEVOLUCAO_FIELD_NUMBER: _ClassVar[int]
    id: str
    obs: str
    condicao_devolucao: str
    def __init__(self, id: _Optional[str] = ..., obs: _Optional[str] = ..., condicao_devolucao: _Optional[str] = ...) -> None: ...

class DevolverResponse(_message.Message):
    __slots__ = ("custodia",)
    CUSTODIA_FIELD_NUMBER: _ClassVar[int]
    custodia: Custodia
    def __init__(self, custodia: _Optional[_Union[Custodia, _Mapping]] = ...) -> None: ...

class MarcarPerdidoRequest(_message.Message):
    __slots__ = ("id", "motivo", "gerar_contas_receber", "valor_cobrado_reposicao")
    ID_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    GERAR_CONTAS_RECEBER_FIELD_NUMBER: _ClassVar[int]
    VALOR_COBRADO_REPOSICAO_FIELD_NUMBER: _ClassVar[int]
    id: str
    motivo: str
    gerar_contas_receber: bool
    valor_cobrado_reposicao: float
    def __init__(self, id: _Optional[str] = ..., motivo: _Optional[str] = ..., gerar_contas_receber: _Optional[bool] = ..., valor_cobrado_reposicao: _Optional[float] = ...) -> None: ...

class MarcarPerdidoResponse(_message.Message):
    __slots__ = ("custodia",)
    CUSTODIA_FIELD_NUMBER: _ClassVar[int]
    custodia: Custodia
    def __init__(self, custodia: _Optional[_Union[Custodia, _Mapping]] = ...) -> None: ...

class MarcarDanificadoRequest(_message.Message):
    __slots__ = ("id", "motivo", "gerar_contas_receber", "valor_cobrado_reposicao")
    ID_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    GERAR_CONTAS_RECEBER_FIELD_NUMBER: _ClassVar[int]
    VALOR_COBRADO_REPOSICAO_FIELD_NUMBER: _ClassVar[int]
    id: str
    motivo: str
    gerar_contas_receber: bool
    valor_cobrado_reposicao: float
    def __init__(self, id: _Optional[str] = ..., motivo: _Optional[str] = ..., gerar_contas_receber: _Optional[bool] = ..., valor_cobrado_reposicao: _Optional[float] = ...) -> None: ...

class MarcarDanificadoResponse(_message.Message):
    __slots__ = ("custodia",)
    CUSTODIA_FIELD_NUMBER: _ClassVar[int]
    custodia: Custodia
    def __init__(self, custodia: _Optional[_Union[Custodia, _Mapping]] = ...) -> None: ...

class SubstituirEquipamentoRequest(_message.Message):
    __slots__ = ("id", "tipo", "motivo", "gerar_contas_receber", "valor_cobrado_reposicao", "novo_produto_id", "novo_serial_id", "novo_serial_number")
    ID_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    GERAR_CONTAS_RECEBER_FIELD_NUMBER: _ClassVar[int]
    VALOR_COBRADO_REPOSICAO_FIELD_NUMBER: _ClassVar[int]
    NOVO_PRODUTO_ID_FIELD_NUMBER: _ClassVar[int]
    NOVO_SERIAL_ID_FIELD_NUMBER: _ClassVar[int]
    NOVO_SERIAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
    id: str
    tipo: TipoSubstituicaoCustodia
    motivo: str
    gerar_contas_receber: bool
    valor_cobrado_reposicao: float
    novo_produto_id: str
    novo_serial_id: str
    novo_serial_number: str
    def __init__(self, id: _Optional[str] = ..., tipo: _Optional[_Union[TipoSubstituicaoCustodia, str]] = ..., motivo: _Optional[str] = ..., gerar_contas_receber: _Optional[bool] = ..., valor_cobrado_reposicao: _Optional[float] = ..., novo_produto_id: _Optional[str] = ..., novo_serial_id: _Optional[str] = ..., novo_serial_number: _Optional[str] = ...) -> None: ...

class SubstituirEquipamentoResponse(_message.Message):
    __slots__ = ("custodia_antiga", "custodia_nova")
    CUSTODIA_ANTIGA_FIELD_NUMBER: _ClassVar[int]
    CUSTODIA_NOVA_FIELD_NUMBER: _ClassVar[int]
    custodia_antiga: Custodia
    custodia_nova: Custodia
    def __init__(self, custodia_antiga: _Optional[_Union[Custodia, _Mapping]] = ..., custodia_nova: _Optional[_Union[Custodia, _Mapping]] = ...) -> None: ...

class ReativarRequest(_message.Message):
    __slots__ = ("id", "motivo")
    ID_FIELD_NUMBER: _ClassVar[int]
    MOTIVO_FIELD_NUMBER: _ClassVar[int]
    id: str
    motivo: str
    def __init__(self, id: _Optional[str] = ..., motivo: _Optional[str] = ...) -> None: ...

class ReativarResponse(_message.Message):
    __slots__ = ("custodia",)
    CUSTODIA_FIELD_NUMBER: _ClassVar[int]
    custodia: Custodia
    def __init__(self, custodia: _Optional[_Union[Custodia, _Mapping]] = ...) -> None: ...

class CreateCustodiaFromContratoRequest(_message.Message):
    __slots__ = ("contrato_id",)
    CONTRATO_ID_FIELD_NUMBER: _ClassVar[int]
    contrato_id: str
    def __init__(self, contrato_id: _Optional[str] = ...) -> None: ...

class CreateCustodiaFromContratoResponse(_message.Message):
    __slots__ = ("custodiaList", "criados", "existentes")
    CUSTODIALIST_FIELD_NUMBER: _ClassVar[int]
    CRIADOS_FIELD_NUMBER: _ClassVar[int]
    EXISTENTES_FIELD_NUMBER: _ClassVar[int]
    custodiaList: _containers.RepeatedCompositeFieldContainer[Custodia]
    criados: int
    existentes: int
    def __init__(self, custodiaList: _Optional[_Iterable[_Union[Custodia, _Mapping]]] = ..., criados: _Optional[int] = ..., existentes: _Optional[int] = ...) -> None: ...

class ValidarSerialEmUsoRequest(_message.Message):
    __slots__ = ("serial_id", "excluir_contrato_id")
    SERIAL_ID_FIELD_NUMBER: _ClassVar[int]
    EXCLUIR_CONTRATO_ID_FIELD_NUMBER: _ClassVar[int]
    serial_id: str
    excluir_contrato_id: str
    def __init__(self, serial_id: _Optional[str] = ..., excluir_contrato_id: _Optional[str] = ...) -> None: ...

class ValidarSerialEmUsoResponse(_message.Message):
    __slots__ = ("em_uso", "contrato_numero_em_uso", "cliente_nome_em_uso")
    EM_USO_FIELD_NUMBER: _ClassVar[int]
    CONTRATO_NUMERO_EM_USO_FIELD_NUMBER: _ClassVar[int]
    CLIENTE_NOME_EM_USO_FIELD_NUMBER: _ClassVar[int]
    em_uso: bool
    contrato_numero_em_uso: int
    cliente_nome_em_uso: str
    def __init__(self, em_uso: _Optional[bool] = ..., contrato_numero_em_uso: _Optional[int] = ..., cliente_nome_em_uso: _Optional[str] = ...) -> None: ...

class ContratoTemAtivoEmUsoRequest(_message.Message):
    __slots__ = ("contrato_id",)
    CONTRATO_ID_FIELD_NUMBER: _ClassVar[int]
    contrato_id: str
    def __init__(self, contrato_id: _Optional[str] = ...) -> None: ...

class ContratoTemAtivoEmUsoResponse(_message.Message):
    __slots__ = ("tem_ativo_em_uso", "serial_numbers")
    TEM_ATIVO_EM_USO_FIELD_NUMBER: _ClassVar[int]
    SERIAL_NUMBERS_FIELD_NUMBER: _ClassVar[int]
    tem_ativo_em_uso: bool
    serial_numbers: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, tem_ativo_em_uso: _Optional[bool] = ..., serial_numbers: _Optional[_Iterable[str]] = ...) -> None: ...

class EmitirNfRetornoRequest(_message.Message):
    __slots__ = ("id", "apenas_gerar")
    ID_FIELD_NUMBER: _ClassVar[int]
    APENAS_GERAR_FIELD_NUMBER: _ClassVar[int]
    id: str
    apenas_gerar: bool
    def __init__(self, id: _Optional[str] = ..., apenas_gerar: _Optional[bool] = ...) -> None: ...

class EmitirNfRetornoResponse(_message.Message):
    __slots__ = ("custodia",)
    CUSTODIA_FIELD_NUMBER: _ClassVar[int]
    custodia: Custodia
    def __init__(self, custodia: _Optional[_Union[Custodia, _Mapping]] = ...) -> None: ...

class EmitirNfPerdaRequest(_message.Message):
    __slots__ = ("id", "apenas_gerar")
    ID_FIELD_NUMBER: _ClassVar[int]
    APENAS_GERAR_FIELD_NUMBER: _ClassVar[int]
    id: str
    apenas_gerar: bool
    def __init__(self, id: _Optional[str] = ..., apenas_gerar: _Optional[bool] = ...) -> None: ...

class EmitirNfPerdaResponse(_message.Message):
    __slots__ = ("custodia",)
    CUSTODIA_FIELD_NUMBER: _ClassVar[int]
    custodia: Custodia
    def __init__(self, custodia: _Optional[_Union[Custodia, _Mapping]] = ...) -> None: ...

class ImprimirCustodiaRequest(_message.Message):
    __slots__ = ("ids", "tipo")
    IDS_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    tipo: TipoTermoCustodia
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., tipo: _Optional[_Union[TipoTermoCustodia, str]] = ...) -> None: ...

class ImprimirCustodiaResponse(_message.Message):
    __slots__ = ("data", "modulo")
    DATA_FIELD_NUMBER: _ClassVar[int]
    MODULO_FIELD_NUMBER: _ClassVar[int]
    data: str
    modulo: str
    def __init__(self, data: _Optional[str] = ..., modulo: _Optional[str] = ...) -> None: ...

class AtualizaNfRemessaContratoRequest(_message.Message):
    __slots__ = ("contrato_id", "nf_remessa_id", "nf_remessa_chave")
    CONTRATO_ID_FIELD_NUMBER: _ClassVar[int]
    NF_REMESSA_ID_FIELD_NUMBER: _ClassVar[int]
    NF_REMESSA_CHAVE_FIELD_NUMBER: _ClassVar[int]
    contrato_id: str
    nf_remessa_id: str
    nf_remessa_chave: str
    def __init__(self, contrato_id: _Optional[str] = ..., nf_remessa_id: _Optional[str] = ..., nf_remessa_chave: _Optional[str] = ...) -> None: ...

class AtualizaNfRemessaContratoResponse(_message.Message):
    __slots__ = ("atualizados",)
    ATUALIZADOS_FIELD_NUMBER: _ClassVar[int]
    atualizados: int
    def __init__(self, atualizados: _Optional[int] = ...) -> None: ...
