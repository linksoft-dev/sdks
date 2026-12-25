import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from linksoft_sdk.pb.plugins.validate import validate_pb2 as _validate_pb2
from linksoft_sdk.pb.plugins.service import service_pb2 as _service_pb2
from linksoft_sdk.pb.common.metadata import metadata_pb2 as _metadata_pb2
from linksoft_sdk.pb.filter import filter_pb2 as _filter_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Ambiente(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AMBIENTE_UNSPECIFIED: _ClassVar[Ambiente]
    AMBIENTE_PRODUCAO: _ClassVar[Ambiente]
    AMBIENTE_HOMOLOGACAO: _ClassVar[Ambiente]

class SituacaoGnre(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_UNSPECIFIED: _ClassVar[SituacaoGnre]
    SITUACAO_DIGITADA: _ClassVar[SituacaoGnre]
    SITUACAO_PROCESSANDO: _ClassVar[SituacaoGnre]
    SITUACAO_EMITIDA: _ClassVar[SituacaoGnre]
    SITUACAO_REJEITADA: _ClassVar[SituacaoGnre]

class TipoGnre(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIPO_GNRE_SIMPLES: _ClassVar[TipoGnre]
    TIPO_GNRE_MULTIPLOS_DOCUMENTOS: _ClassVar[TipoGnre]
    TIPO_GNRE_MULTIPLAS_RECEITAS: _ClassVar[TipoGnre]

class PeriodoReferencia(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PERIODO_MENSAL: _ClassVar[PeriodoReferencia]
    PERIODO_PRIMEIRA_QUINZENA: _ClassVar[PeriodoReferencia]
    PERIODO_SEGUNDA_QUINZENA: _ClassVar[PeriodoReferencia]
    PERIODO_PRIMEIRO_DECENDIO: _ClassVar[PeriodoReferencia]
    PERIODO_SEGUNDO_DECENDIO: _ClassVar[PeriodoReferencia]
    PERIODO_TERCEIRO_DECENDIO: _ClassVar[PeriodoReferencia]
AMBIENTE_UNSPECIFIED: Ambiente
AMBIENTE_PRODUCAO: Ambiente
AMBIENTE_HOMOLOGACAO: Ambiente
SITUACAO_UNSPECIFIED: SituacaoGnre
SITUACAO_DIGITADA: SituacaoGnre
SITUACAO_PROCESSANDO: SituacaoGnre
SITUACAO_EMITIDA: SituacaoGnre
SITUACAO_REJEITADA: SituacaoGnre
TIPO_GNRE_SIMPLES: TipoGnre
TIPO_GNRE_MULTIPLOS_DOCUMENTOS: TipoGnre
TIPO_GNRE_MULTIPLAS_RECEITAS: TipoGnre
PERIODO_MENSAL: PeriodoReferencia
PERIODO_PRIMEIRA_QUINZENA: PeriodoReferencia
PERIODO_SEGUNDA_QUINZENA: PeriodoReferencia
PERIODO_PRIMEIRO_DECENDIO: PeriodoReferencia
PERIODO_SEGUNDO_DECENDIO: PeriodoReferencia
PERIODO_TERCEIRO_DECENDIO: PeriodoReferencia

class Contribuinte(_message.Message):
    __slots__ = ("cpf_cnpj", "ie", "razao_social", "municipio_codigo", "uf", "endereco", "cep", "telefone")
    CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    IE_FIELD_NUMBER: _ClassVar[int]
    RAZAO_SOCIAL_FIELD_NUMBER: _ClassVar[int]
    MUNICIPIO_CODIGO_FIELD_NUMBER: _ClassVar[int]
    UF_FIELD_NUMBER: _ClassVar[int]
    ENDERECO_FIELD_NUMBER: _ClassVar[int]
    CEP_FIELD_NUMBER: _ClassVar[int]
    TELEFONE_FIELD_NUMBER: _ClassVar[int]
    cpf_cnpj: str
    ie: str
    razao_social: str
    municipio_codigo: str
    uf: str
    endereco: str
    cep: str
    telefone: str
    def __init__(self, cpf_cnpj: _Optional[str] = ..., ie: _Optional[str] = ..., razao_social: _Optional[str] = ..., municipio_codigo: _Optional[str] = ..., uf: _Optional[str] = ..., endereco: _Optional[str] = ..., cep: _Optional[str] = ..., telefone: _Optional[str] = ...) -> None: ...

class DocumentoOrigem(_message.Message):
    __slots__ = ("tipo", "numero")
    TIPO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    tipo: str
    numero: str
    def __init__(self, tipo: _Optional[str] = ..., numero: _Optional[str] = ...) -> None: ...

class Referencia(_message.Message):
    __slots__ = ("periodo", "mes", "ano", "parcela")
    PERIODO_FIELD_NUMBER: _ClassVar[int]
    MES_FIELD_NUMBER: _ClassVar[int]
    ANO_FIELD_NUMBER: _ClassVar[int]
    PARCELA_FIELD_NUMBER: _ClassVar[int]
    periodo: PeriodoReferencia
    mes: int
    ano: int
    parcela: int
    def __init__(self, periodo: _Optional[_Union[PeriodoReferencia, str]] = ..., mes: _Optional[int] = ..., ano: _Optional[int] = ..., parcela: _Optional[int] = ...) -> None: ...

class Valor(_message.Message):
    __slots__ = ("tipo", "valor")
    TIPO_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    tipo: str
    valor: float
    def __init__(self, tipo: _Optional[str] = ..., valor: _Optional[float] = ...) -> None: ...

class CampoExtra(_message.Message):
    __slots__ = ("codigo", "valor")
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    codigo: str
    valor: str
    def __init__(self, codigo: _Optional[str] = ..., valor: _Optional[str] = ...) -> None: ...

class ItemGnre(_message.Message):
    __slots__ = ("id", "receita", "detalhamento_receita", "documento_origem", "produto", "referencia", "data_vencimento", "valores", "convenio", "campos_extras", "destinatario", "numero_controle", "numero_controle_fecp")
    ID_FIELD_NUMBER: _ClassVar[int]
    RECEITA_FIELD_NUMBER: _ClassVar[int]
    DETALHAMENTO_RECEITA_FIELD_NUMBER: _ClassVar[int]
    DOCUMENTO_ORIGEM_FIELD_NUMBER: _ClassVar[int]
    PRODUTO_FIELD_NUMBER: _ClassVar[int]
    REFERENCIA_FIELD_NUMBER: _ClassVar[int]
    DATA_VENCIMENTO_FIELD_NUMBER: _ClassVar[int]
    VALORES_FIELD_NUMBER: _ClassVar[int]
    CONVENIO_FIELD_NUMBER: _ClassVar[int]
    CAMPOS_EXTRAS_FIELD_NUMBER: _ClassVar[int]
    DESTINATARIO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_CONTROLE_FIELD_NUMBER: _ClassVar[int]
    NUMERO_CONTROLE_FECP_FIELD_NUMBER: _ClassVar[int]
    id: str
    receita: str
    detalhamento_receita: str
    documento_origem: DocumentoOrigem
    produto: str
    referencia: Referencia
    data_vencimento: _timestamp_pb2.Timestamp
    valores: _containers.RepeatedCompositeFieldContainer[Valor]
    convenio: str
    campos_extras: _containers.RepeatedCompositeFieldContainer[CampoExtra]
    destinatario: Contribuinte
    numero_controle: str
    numero_controle_fecp: str
    def __init__(self, id: _Optional[str] = ..., receita: _Optional[str] = ..., detalhamento_receita: _Optional[str] = ..., documento_origem: _Optional[_Union[DocumentoOrigem, _Mapping]] = ..., produto: _Optional[str] = ..., referencia: _Optional[_Union[Referencia, _Mapping]] = ..., data_vencimento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., valores: _Optional[_Iterable[_Union[Valor, _Mapping]]] = ..., convenio: _Optional[str] = ..., campos_extras: _Optional[_Iterable[_Union[CampoExtra, _Mapping]]] = ..., destinatario: _Optional[_Union[Contribuinte, _Mapping]] = ..., numero_controle: _Optional[str] = ..., numero_controle_fecp: _Optional[str] = ...) -> None: ...

class Rejeicao(_message.Message):
    __slots__ = ("codigo", "descricao", "campo")
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    CAMPO_FIELD_NUMBER: _ClassVar[int]
    codigo: str
    descricao: str
    campo: str
    def __init__(self, codigo: _Optional[str] = ..., descricao: _Optional[str] = ..., campo: _Optional[str] = ...) -> None: ...

class Gnre(_message.Message):
    __slots__ = ("created_at", "updated_at", "user_id", "user_name", "id", "fields", "ambiente", "situacao", "tipo_gnre", "uf_favorecida", "itens", "valor_total", "data_pagamento", "identificador_guia", "nfe_ids", "nfe_chave", "nfe_numero", "numero_recibo", "data_hora_recibo", "tempo_estimado_proc", "situacao_guia", "situacao_processamento", "linha_digitavel", "codigo_barras", "nosso_numero", "data_limite_pagamento", "informacoes_complementares", "rejeicoes", "pdf_link", "xml_envio", "xml_retorno")
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    AMBIENTE_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    TIPO_GNRE_FIELD_NUMBER: _ClassVar[int]
    UF_FAVORECIDA_FIELD_NUMBER: _ClassVar[int]
    ITENS_FIELD_NUMBER: _ClassVar[int]
    VALOR_TOTAL_FIELD_NUMBER: _ClassVar[int]
    DATA_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    IDENTIFICADOR_GUIA_FIELD_NUMBER: _ClassVar[int]
    NFE_IDS_FIELD_NUMBER: _ClassVar[int]
    NFE_CHAVE_FIELD_NUMBER: _ClassVar[int]
    NFE_NUMERO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_RECIBO_FIELD_NUMBER: _ClassVar[int]
    DATA_HORA_RECIBO_FIELD_NUMBER: _ClassVar[int]
    TEMPO_ESTIMADO_PROC_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_GUIA_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_PROCESSAMENTO_FIELD_NUMBER: _ClassVar[int]
    LINHA_DIGITAVEL_FIELD_NUMBER: _ClassVar[int]
    CODIGO_BARRAS_FIELD_NUMBER: _ClassVar[int]
    NOSSO_NUMERO_FIELD_NUMBER: _ClassVar[int]
    DATA_LIMITE_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    INFORMACOES_COMPLEMENTARES_FIELD_NUMBER: _ClassVar[int]
    REJEICOES_FIELD_NUMBER: _ClassVar[int]
    PDF_LINK_FIELD_NUMBER: _ClassVar[int]
    XML_ENVIO_FIELD_NUMBER: _ClassVar[int]
    XML_RETORNO_FIELD_NUMBER: _ClassVar[int]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    user_id: str
    user_name: str
    id: str
    fields: _metadata_pb2.BasicFields
    ambiente: Ambiente
    situacao: SituacaoGnre
    tipo_gnre: TipoGnre
    uf_favorecida: str
    itens: _containers.RepeatedCompositeFieldContainer[ItemGnre]
    valor_total: float
    data_pagamento: _timestamp_pb2.Timestamp
    identificador_guia: str
    nfe_ids: _containers.RepeatedScalarFieldContainer[str]
    nfe_chave: str
    nfe_numero: int
    numero_recibo: str
    data_hora_recibo: _timestamp_pb2.Timestamp
    tempo_estimado_proc: int
    situacao_guia: str
    situacao_processamento: str
    linha_digitavel: str
    codigo_barras: str
    nosso_numero: str
    data_limite_pagamento: _timestamp_pb2.Timestamp
    informacoes_complementares: _containers.RepeatedScalarFieldContainer[str]
    rejeicoes: _containers.RepeatedCompositeFieldContainer[Rejeicao]
    pdf_link: str
    xml_envio: str
    xml_retorno: str
    def __init__(self, created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., id: _Optional[str] = ..., fields: _Optional[_Union[_metadata_pb2.BasicFields, _Mapping]] = ..., ambiente: _Optional[_Union[Ambiente, str]] = ..., situacao: _Optional[_Union[SituacaoGnre, str]] = ..., tipo_gnre: _Optional[_Union[TipoGnre, str]] = ..., uf_favorecida: _Optional[str] = ..., itens: _Optional[_Iterable[_Union[ItemGnre, _Mapping]]] = ..., valor_total: _Optional[float] = ..., data_pagamento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., identificador_guia: _Optional[str] = ..., nfe_ids: _Optional[_Iterable[str]] = ..., nfe_chave: _Optional[str] = ..., nfe_numero: _Optional[int] = ..., numero_recibo: _Optional[str] = ..., data_hora_recibo: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., tempo_estimado_proc: _Optional[int] = ..., situacao_guia: _Optional[str] = ..., situacao_processamento: _Optional[str] = ..., linha_digitavel: _Optional[str] = ..., codigo_barras: _Optional[str] = ..., nosso_numero: _Optional[str] = ..., data_limite_pagamento: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., informacoes_complementares: _Optional[_Iterable[str]] = ..., rejeicoes: _Optional[_Iterable[_Union[Rejeicao, _Mapping]]] = ..., pdf_link: _Optional[str] = ..., xml_envio: _Optional[str] = ..., xml_retorno: _Optional[str] = ...) -> None: ...

class ConfigUfCampoAdicional(_message.Message):
    __slots__ = ("codigo", "titulo", "tipo", "tamanho", "casas_decimais", "obrigatorio")
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    TITULO_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    TAMANHO_FIELD_NUMBER: _ClassVar[int]
    CASAS_DECIMAIS_FIELD_NUMBER: _ClassVar[int]
    OBRIGATORIO_FIELD_NUMBER: _ClassVar[int]
    codigo: str
    titulo: str
    tipo: str
    tamanho: int
    casas_decimais: int
    obrigatorio: bool
    def __init__(self, codigo: _Optional[str] = ..., titulo: _Optional[str] = ..., tipo: _Optional[str] = ..., tamanho: _Optional[int] = ..., casas_decimais: _Optional[int] = ..., obrigatorio: _Optional[bool] = ...) -> None: ...

class ConfigUfCodigoDescricao(_message.Message):
    __slots__ = ("codigo", "descricao")
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    codigo: str
    descricao: str
    def __init__(self, codigo: _Optional[str] = ..., descricao: _Optional[str] = ...) -> None: ...

class ConfigUfReceita(_message.Message):
    __slots__ = ("codigo", "descricao", "courier", "exige_contribuinte_emitente", "exige_detalhamento_receita", "detalhamentos", "exige_produto", "produtos", "exige_periodo_referencia", "exige_periodo_apuracao", "periodos_apuracao", "exige_parcela", "valor_exigido", "exige_documento_origem", "tipos_documentos_origem", "exige_contribuinte_destinatario", "exige_data_vencimento", "exige_data_pagamento", "exige_convenio", "exige_valor_fecp", "exige_campos_adicionais", "campos_adicionais")
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    COURIER_FIELD_NUMBER: _ClassVar[int]
    EXIGE_CONTRIBUINTE_EMITENTE_FIELD_NUMBER: _ClassVar[int]
    EXIGE_DETALHAMENTO_RECEITA_FIELD_NUMBER: _ClassVar[int]
    DETALHAMENTOS_FIELD_NUMBER: _ClassVar[int]
    EXIGE_PRODUTO_FIELD_NUMBER: _ClassVar[int]
    PRODUTOS_FIELD_NUMBER: _ClassVar[int]
    EXIGE_PERIODO_REFERENCIA_FIELD_NUMBER: _ClassVar[int]
    EXIGE_PERIODO_APURACAO_FIELD_NUMBER: _ClassVar[int]
    PERIODOS_APURACAO_FIELD_NUMBER: _ClassVar[int]
    EXIGE_PARCELA_FIELD_NUMBER: _ClassVar[int]
    VALOR_EXIGIDO_FIELD_NUMBER: _ClassVar[int]
    EXIGE_DOCUMENTO_ORIGEM_FIELD_NUMBER: _ClassVar[int]
    TIPOS_DOCUMENTOS_ORIGEM_FIELD_NUMBER: _ClassVar[int]
    EXIGE_CONTRIBUINTE_DESTINATARIO_FIELD_NUMBER: _ClassVar[int]
    EXIGE_DATA_VENCIMENTO_FIELD_NUMBER: _ClassVar[int]
    EXIGE_DATA_PAGAMENTO_FIELD_NUMBER: _ClassVar[int]
    EXIGE_CONVENIO_FIELD_NUMBER: _ClassVar[int]
    EXIGE_VALOR_FECP_FIELD_NUMBER: _ClassVar[int]
    EXIGE_CAMPOS_ADICIONAIS_FIELD_NUMBER: _ClassVar[int]
    CAMPOS_ADICIONAIS_FIELD_NUMBER: _ClassVar[int]
    codigo: str
    descricao: str
    courier: bool
    exige_contribuinte_emitente: bool
    exige_detalhamento_receita: bool
    detalhamentos: _containers.RepeatedCompositeFieldContainer[ConfigUfCodigoDescricao]
    exige_produto: bool
    produtos: _containers.RepeatedCompositeFieldContainer[ConfigUfCodigoDescricao]
    exige_periodo_referencia: bool
    exige_periodo_apuracao: bool
    periodos_apuracao: _containers.RepeatedCompositeFieldContainer[ConfigUfCodigoDescricao]
    exige_parcela: bool
    valor_exigido: str
    exige_documento_origem: bool
    tipos_documentos_origem: _containers.RepeatedCompositeFieldContainer[ConfigUfCodigoDescricao]
    exige_contribuinte_destinatario: bool
    exige_data_vencimento: bool
    exige_data_pagamento: bool
    exige_convenio: bool
    exige_valor_fecp: bool
    exige_campos_adicionais: bool
    campos_adicionais: _containers.RepeatedCompositeFieldContainer[ConfigUfCampoAdicional]
    def __init__(self, codigo: _Optional[str] = ..., descricao: _Optional[str] = ..., courier: _Optional[bool] = ..., exige_contribuinte_emitente: _Optional[bool] = ..., exige_detalhamento_receita: _Optional[bool] = ..., detalhamentos: _Optional[_Iterable[_Union[ConfigUfCodigoDescricao, _Mapping]]] = ..., exige_produto: _Optional[bool] = ..., produtos: _Optional[_Iterable[_Union[ConfigUfCodigoDescricao, _Mapping]]] = ..., exige_periodo_referencia: _Optional[bool] = ..., exige_periodo_apuracao: _Optional[bool] = ..., periodos_apuracao: _Optional[_Iterable[_Union[ConfigUfCodigoDescricao, _Mapping]]] = ..., exige_parcela: _Optional[bool] = ..., valor_exigido: _Optional[str] = ..., exige_documento_origem: _Optional[bool] = ..., tipos_documentos_origem: _Optional[_Iterable[_Union[ConfigUfCodigoDescricao, _Mapping]]] = ..., exige_contribuinte_destinatario: _Optional[bool] = ..., exige_data_vencimento: _Optional[bool] = ..., exige_data_pagamento: _Optional[bool] = ..., exige_convenio: _Optional[bool] = ..., exige_valor_fecp: _Optional[bool] = ..., exige_campos_adicionais: _Optional[bool] = ..., campos_adicionais: _Optional[_Iterable[_Union[ConfigUfCampoAdicional, _Mapping]]] = ...) -> None: ...

class GnreConfigUf(_message.Message):
    __slots__ = ("id", "ambiente", "uf", "situacao_codigo", "situacao_descricao", "exige_uf_favorecida", "exige_receita", "receitas", "atualizado_em")
    ID_FIELD_NUMBER: _ClassVar[int]
    AMBIENTE_FIELD_NUMBER: _ClassVar[int]
    UF_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_CODIGO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    EXIGE_UF_FAVORECIDA_FIELD_NUMBER: _ClassVar[int]
    EXIGE_RECEITA_FIELD_NUMBER: _ClassVar[int]
    RECEITAS_FIELD_NUMBER: _ClassVar[int]
    ATUALIZADO_EM_FIELD_NUMBER: _ClassVar[int]
    id: str
    ambiente: Ambiente
    uf: str
    situacao_codigo: str
    situacao_descricao: str
    exige_uf_favorecida: bool
    exige_receita: bool
    receitas: _containers.RepeatedCompositeFieldContainer[ConfigUfReceita]
    atualizado_em: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., ambiente: _Optional[_Union[Ambiente, str]] = ..., uf: _Optional[str] = ..., situacao_codigo: _Optional[str] = ..., situacao_descricao: _Optional[str] = ..., exige_uf_favorecida: _Optional[bool] = ..., exige_receita: _Optional[bool] = ..., receitas: _Optional[_Iterable[_Union[ConfigUfReceita, _Mapping]]] = ..., atualizado_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CreateGnreRequest(_message.Message):
    __slots__ = ("gnre",)
    GNRE_FIELD_NUMBER: _ClassVar[int]
    gnre: Gnre
    def __init__(self, gnre: _Optional[_Union[Gnre, _Mapping]] = ...) -> None: ...

class CreateGnreResponse(_message.Message):
    __slots__ = ("gnre",)
    GNRE_FIELD_NUMBER: _ClassVar[int]
    gnre: Gnre
    def __init__(self, gnre: _Optional[_Union[Gnre, _Mapping]] = ...) -> None: ...

class UpdateGnreRequest(_message.Message):
    __slots__ = ("id", "gnre", "update_mask")
    ID_FIELD_NUMBER: _ClassVar[int]
    GNRE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    gnre: Gnre
    update_mask: _metadata_pb2.FieldMask
    def __init__(self, id: _Optional[str] = ..., gnre: _Optional[_Union[Gnre, _Mapping]] = ..., update_mask: _Optional[_Union[_metadata_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateGnreResponse(_message.Message):
    __slots__ = ("gnre",)
    GNRE_FIELD_NUMBER: _ClassVar[int]
    gnre: Gnre
    def __init__(self, gnre: _Optional[_Union[Gnre, _Mapping]] = ...) -> None: ...

class DeleteGnreRequest(_message.Message):
    __slots__ = ("id", "hard")
    ID_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    hard: bool
    def __init__(self, id: _Optional[str] = ..., hard: _Optional[bool] = ...) -> None: ...

class DeleteGnreResponse(_message.Message):
    __slots__ = ("success",)
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    success: bool
    def __init__(self, success: _Optional[bool] = ...) -> None: ...

class GetGnreRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetGnreResponse(_message.Message):
    __slots__ = ("gnre",)
    GNRE_FIELD_NUMBER: _ClassVar[int]
    gnre: Gnre
    def __init__(self, gnre: _Optional[_Union[Gnre, _Mapping]] = ...) -> None: ...

class ListGnreRequest(_message.Message):
    __slots__ = ("ids", "main", "situacao", "uf_favorecida", "nfe_chave", "created_at_gte", "created_at_lte", "page_size", "page_token", "filter")
    IDS_FIELD_NUMBER: _ClassVar[int]
    MAIN_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    UF_FAVORECIDA_FIELD_NUMBER: _ClassVar[int]
    NFE_CHAVE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_GTE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_LTE_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    main: str
    situacao: _containers.RepeatedScalarFieldContainer[str]
    uf_favorecida: str
    nfe_chave: str
    created_at_gte: _timestamp_pb2.Timestamp
    created_at_lte: _timestamp_pb2.Timestamp
    page_size: int
    page_token: str
    filter: _filter_pb2.Filter
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., main: _Optional[str] = ..., situacao: _Optional[_Iterable[str]] = ..., uf_favorecida: _Optional[str] = ..., nfe_chave: _Optional[str] = ..., created_at_gte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., created_at_lte: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., filter: _Optional[_Union[_filter_pb2.Filter, _Mapping]] = ...) -> None: ...

class ListGnreResponse(_message.Message):
    __slots__ = ("gnre_list", "total")
    GNRE_LIST_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    gnre_list: _containers.RepeatedCompositeFieldContainer[Gnre]
    total: int
    def __init__(self, gnre_list: _Optional[_Iterable[_Union[Gnre, _Mapping]]] = ..., total: _Optional[int] = ...) -> None: ...

class EmitirRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class EmitirResponse(_message.Message):
    __slots__ = ("gnre", "mensagem")
    GNRE_FIELD_NUMBER: _ClassVar[int]
    MENSAGEM_FIELD_NUMBER: _ClassVar[int]
    gnre: Gnre
    mensagem: str
    def __init__(self, gnre: _Optional[_Union[Gnre, _Mapping]] = ..., mensagem: _Optional[str] = ...) -> None: ...

class ConsultaReciboRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ConsultaReciboResponse(_message.Message):
    __slots__ = ("gnre", "mensagem")
    GNRE_FIELD_NUMBER: _ClassVar[int]
    MENSAGEM_FIELD_NUMBER: _ClassVar[int]
    gnre: Gnre
    mensagem: str
    def __init__(self, gnre: _Optional[_Union[Gnre, _Mapping]] = ..., mensagem: _Optional[str] = ...) -> None: ...

class ConfigUfRequest(_message.Message):
    __slots__ = ("uf", "atualiza")
    UF_FIELD_NUMBER: _ClassVar[int]
    ATUALIZA_FIELD_NUMBER: _ClassVar[int]
    uf: str
    atualiza: bool
    def __init__(self, uf: _Optional[str] = ..., atualiza: _Optional[bool] = ...) -> None: ...

class ConfigUfResponse(_message.Message):
    __slots__ = ("config",)
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    config: GnreConfigUf
    def __init__(self, config: _Optional[_Union[GnreConfigUf, _Mapping]] = ...) -> None: ...

class GeraDeNfeRequest(_message.Message):
    __slots__ = ("nfe_ids",)
    NFE_IDS_FIELD_NUMBER: _ClassVar[int]
    nfe_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, nfe_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class GeraDeNfeResponse(_message.Message):
    __slots__ = ("gnre", "config")
    GNRE_FIELD_NUMBER: _ClassVar[int]
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    gnre: Gnre
    config: GnreConfigUf
    def __init__(self, gnre: _Optional[_Union[Gnre, _Mapping]] = ..., config: _Optional[_Union[GnreConfigUf, _Mapping]] = ...) -> None: ...
