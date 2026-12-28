import datetime

from google.api import annotations_pb2 as _annotations_pb2
from google.api import field_behavior_pb2 as _field_behavior_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Tributo(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TRIBUTO_UNSPECIFIED: _ClassVar[Tributo]
    TRIBUTO_CBS: _ClassVar[Tributo]
    TRIBUTO_IBS: _ClassVar[Tributo]
    TRIBUTO_IS: _ClassVar[Tributo]
    TRIBUTO_ICMS: _ClassVar[Tributo]
    TRIBUTO_ICMS_ST: _ClassVar[Tributo]
    TRIBUTO_IPI: _ClassVar[Tributo]
    TRIBUTO_PIS: _ClassVar[Tributo]
    TRIBUTO_COFINS: _ClassVar[Tributo]
    TRIBUTO_ISS: _ClassVar[Tributo]

class Natureza(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NATUREZA_UNSPECIFIED: _ClassVar[Natureza]
    NATUREZA_DEBITO: _ClassVar[Natureza]
    NATUREZA_ESTORNO_DEBITO: _ClassVar[Natureza]
    NATUREZA_CREDITO: _ClassVar[Natureza]
    NATUREZA_ESTORNO_CREDITO: _ClassVar[Natureza]

class Situacao(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_UNSPECIFIED: _ClassVar[Situacao]
    SITUACAO_ABERTA: _ClassVar[Situacao]
    SITUACAO_CONCLUIDA: _ClassVar[Situacao]

class Gravidade(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GRAVIDADE_UNSPECIFIED: _ClassVar[Gravidade]
    GRAVIDADE_INFORMACAO: _ClassVar[Gravidade]
    GRAVIDADE_ATENCAO: _ClassVar[Gravidade]
    GRAVIDADE_ERRO: _ClassVar[Gravidade]

class SituacaoFisco(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_FISCO_UNSPECIFIED: _ClassVar[SituacaoFisco]
    SITUACAO_FISCO_SEM_INTEGRACAO: _ClassVar[SituacaoFisco]
    SITUACAO_FISCO_NUNCA_CONSULTADO: _ClassVar[SituacaoFisco]
    SITUACAO_FISCO_AGUARDANDO: _ClassVar[SituacaoFisco]
    SITUACAO_FISCO_ATUALIZADO: _ClassVar[SituacaoFisco]
    SITUACAO_FISCO_FALHA: _ClassVar[SituacaoFisco]

class SituacaoCredito(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SITUACAO_CREDITO_UNSPECIFIED: _ClassVar[SituacaoCredito]
    SITUACAO_CREDITO_SEM_RETORNO: _ClassVar[SituacaoCredito]
    SITUACAO_CREDITO_LIBERADO: _ClassVar[SituacaoCredito]
    SITUACAO_CREDITO_PENDENTE: _ClassVar[SituacaoCredito]
    SITUACAO_CREDITO_SEM_DIREITO: _ClassVar[SituacaoCredito]
TRIBUTO_UNSPECIFIED: Tributo
TRIBUTO_CBS: Tributo
TRIBUTO_IBS: Tributo
TRIBUTO_IS: Tributo
TRIBUTO_ICMS: Tributo
TRIBUTO_ICMS_ST: Tributo
TRIBUTO_IPI: Tributo
TRIBUTO_PIS: Tributo
TRIBUTO_COFINS: Tributo
TRIBUTO_ISS: Tributo
NATUREZA_UNSPECIFIED: Natureza
NATUREZA_DEBITO: Natureza
NATUREZA_ESTORNO_DEBITO: Natureza
NATUREZA_CREDITO: Natureza
NATUREZA_ESTORNO_CREDITO: Natureza
SITUACAO_UNSPECIFIED: Situacao
SITUACAO_ABERTA: Situacao
SITUACAO_CONCLUIDA: Situacao
GRAVIDADE_UNSPECIFIED: Gravidade
GRAVIDADE_INFORMACAO: Gravidade
GRAVIDADE_ATENCAO: Gravidade
GRAVIDADE_ERRO: Gravidade
SITUACAO_FISCO_UNSPECIFIED: SituacaoFisco
SITUACAO_FISCO_SEM_INTEGRACAO: SituacaoFisco
SITUACAO_FISCO_NUNCA_CONSULTADO: SituacaoFisco
SITUACAO_FISCO_AGUARDANDO: SituacaoFisco
SITUACAO_FISCO_ATUALIZADO: SituacaoFisco
SITUACAO_FISCO_FALHA: SituacaoFisco
SITUACAO_CREDITO_UNSPECIFIED: SituacaoCredito
SITUACAO_CREDITO_SEM_RETORNO: SituacaoCredito
SITUACAO_CREDITO_LIBERADO: SituacaoCredito
SITUACAO_CREDITO_PENDENTE: SituacaoCredito
SITUACAO_CREDITO_SEM_DIREITO: SituacaoCredito

class Apuracao(_message.Message):
    __slots__ = ("id", "competencia", "situacao", "regime_tributario", "regime_tributario_nome", "receita_bruta", "tributos", "concluida_em", "concluida_por_id", "concluida_por_nome", "observacao")
    ID_FIELD_NUMBER: _ClassVar[int]
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    REGIME_TRIBUTARIO_FIELD_NUMBER: _ClassVar[int]
    REGIME_TRIBUTARIO_NOME_FIELD_NUMBER: _ClassVar[int]
    RECEITA_BRUTA_FIELD_NUMBER: _ClassVar[int]
    TRIBUTOS_FIELD_NUMBER: _ClassVar[int]
    CONCLUIDA_EM_FIELD_NUMBER: _ClassVar[int]
    CONCLUIDA_POR_ID_FIELD_NUMBER: _ClassVar[int]
    CONCLUIDA_POR_NOME_FIELD_NUMBER: _ClassVar[int]
    OBSERVACAO_FIELD_NUMBER: _ClassVar[int]
    id: str
    competencia: str
    situacao: Situacao
    regime_tributario: str
    regime_tributario_nome: str
    receita_bruta: float
    tributos: _containers.RepeatedCompositeFieldContainer[TributoApurado]
    concluida_em: _timestamp_pb2.Timestamp
    concluida_por_id: str
    concluida_por_nome: str
    observacao: str
    def __init__(self, id: _Optional[str] = ..., competencia: _Optional[str] = ..., situacao: _Optional[_Union[Situacao, str]] = ..., regime_tributario: _Optional[str] = ..., regime_tributario_nome: _Optional[str] = ..., receita_bruta: _Optional[float] = ..., tributos: _Optional[_Iterable[_Union[TributoApurado, _Mapping]]] = ..., concluida_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., concluida_por_id: _Optional[str] = ..., concluida_por_nome: _Optional[str] = ..., observacao: _Optional[str] = ...) -> None: ...

class TributoApurado(_message.Message):
    __slots__ = ("tributo", "nome", "debitos", "estornos_debito", "creditos", "estornos_credito", "saldo_credor_anterior", "saldo_a_recolher", "saldo_credor", "informativo", "sem_credito", "observacao", "grupos")
    TRIBUTO_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    DEBITOS_FIELD_NUMBER: _ClassVar[int]
    ESTORNOS_DEBITO_FIELD_NUMBER: _ClassVar[int]
    CREDITOS_FIELD_NUMBER: _ClassVar[int]
    ESTORNOS_CREDITO_FIELD_NUMBER: _ClassVar[int]
    SALDO_CREDOR_ANTERIOR_FIELD_NUMBER: _ClassVar[int]
    SALDO_A_RECOLHER_FIELD_NUMBER: _ClassVar[int]
    SALDO_CREDOR_FIELD_NUMBER: _ClassVar[int]
    INFORMATIVO_FIELD_NUMBER: _ClassVar[int]
    SEM_CREDITO_FIELD_NUMBER: _ClassVar[int]
    OBSERVACAO_FIELD_NUMBER: _ClassVar[int]
    GRUPOS_FIELD_NUMBER: _ClassVar[int]
    tributo: Tributo
    nome: str
    debitos: float
    estornos_debito: float
    creditos: float
    estornos_credito: float
    saldo_credor_anterior: float
    saldo_a_recolher: float
    saldo_credor: float
    informativo: bool
    sem_credito: bool
    observacao: str
    grupos: _containers.RepeatedCompositeFieldContainer[GrupoApurado]
    def __init__(self, tributo: _Optional[_Union[Tributo, str]] = ..., nome: _Optional[str] = ..., debitos: _Optional[float] = ..., estornos_debito: _Optional[float] = ..., creditos: _Optional[float] = ..., estornos_credito: _Optional[float] = ..., saldo_credor_anterior: _Optional[float] = ..., saldo_a_recolher: _Optional[float] = ..., saldo_credor: _Optional[float] = ..., informativo: _Optional[bool] = ..., sem_credito: _Optional[bool] = ..., observacao: _Optional[str] = ..., grupos: _Optional[_Iterable[_Union[GrupoApurado, _Mapping]]] = ...) -> None: ...

class GrupoApurado(_message.Message):
    __slots__ = ("natureza", "natureza_nome", "cst", "classificacao", "descricao", "aliquota", "base", "valor", "documentos")
    NATUREZA_FIELD_NUMBER: _ClassVar[int]
    NATUREZA_NOME_FIELD_NUMBER: _ClassVar[int]
    CST_FIELD_NUMBER: _ClassVar[int]
    CLASSIFICACAO_FIELD_NUMBER: _ClassVar[int]
    DESCRICAO_FIELD_NUMBER: _ClassVar[int]
    ALIQUOTA_FIELD_NUMBER: _ClassVar[int]
    BASE_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    DOCUMENTOS_FIELD_NUMBER: _ClassVar[int]
    natureza: Natureza
    natureza_nome: str
    cst: str
    classificacao: str
    descricao: str
    aliquota: float
    base: float
    valor: float
    documentos: int
    def __init__(self, natureza: _Optional[_Union[Natureza, str]] = ..., natureza_nome: _Optional[str] = ..., cst: _Optional[str] = ..., classificacao: _Optional[str] = ..., descricao: _Optional[str] = ..., aliquota: _Optional[float] = ..., base: _Optional[float] = ..., valor: _Optional[float] = ..., documentos: _Optional[int] = ...) -> None: ...

class Alerta(_message.Message):
    __slots__ = ("codigo", "gravidade", "mensagem", "quantidade", "valor", "tipo_documento", "situacao")
    CODIGO_FIELD_NUMBER: _ClassVar[int]
    GRAVIDADE_FIELD_NUMBER: _ClassVar[int]
    MENSAGEM_FIELD_NUMBER: _ClassVar[int]
    QUANTIDADE_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    TIPO_DOCUMENTO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    codigo: str
    gravidade: Gravidade
    mensagem: str
    quantidade: int
    valor: float
    tipo_documento: str
    situacao: str
    def __init__(self, codigo: _Optional[str] = ..., gravidade: _Optional[_Union[Gravidade, str]] = ..., mensagem: _Optional[str] = ..., quantidade: _Optional[int] = ..., valor: _Optional[float] = ..., tipo_documento: _Optional[str] = ..., situacao: _Optional[str] = ...) -> None: ...

class ResumoRequest(_message.Message):
    __slots__ = ("competencia",)
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    competencia: str
    def __init__(self, competencia: _Optional[str] = ...) -> None: ...

class ResumoResponse(_message.Message):
    __slots__ = ("apuracao", "alertas", "regras")
    APURACAO_FIELD_NUMBER: _ClassVar[int]
    ALERTAS_FIELD_NUMBER: _ClassVar[int]
    REGRAS_FIELD_NUMBER: _ClassVar[int]
    apuracao: Apuracao
    alertas: _containers.RepeatedCompositeFieldContainer[Alerta]
    regras: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, apuracao: _Optional[_Union[Apuracao, _Mapping]] = ..., alertas: _Optional[_Iterable[_Union[Alerta, _Mapping]]] = ..., regras: _Optional[_Iterable[str]] = ...) -> None: ...

class ListDocumentosRequest(_message.Message):
    __slots__ = ("competencia", "tributo", "natureza", "cst", "classificacao", "aliquota", "filtra_grupo", "pagina", "por_pagina")
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    TRIBUTO_FIELD_NUMBER: _ClassVar[int]
    NATUREZA_FIELD_NUMBER: _ClassVar[int]
    CST_FIELD_NUMBER: _ClassVar[int]
    CLASSIFICACAO_FIELD_NUMBER: _ClassVar[int]
    ALIQUOTA_FIELD_NUMBER: _ClassVar[int]
    FILTRA_GRUPO_FIELD_NUMBER: _ClassVar[int]
    PAGINA_FIELD_NUMBER: _ClassVar[int]
    POR_PAGINA_FIELD_NUMBER: _ClassVar[int]
    competencia: str
    tributo: Tributo
    natureza: Natureza
    cst: str
    classificacao: str
    aliquota: float
    filtra_grupo: bool
    pagina: int
    por_pagina: int
    def __init__(self, competencia: _Optional[str] = ..., tributo: _Optional[_Union[Tributo, str]] = ..., natureza: _Optional[_Union[Natureza, str]] = ..., cst: _Optional[str] = ..., classificacao: _Optional[str] = ..., aliquota: _Optional[float] = ..., filtra_grupo: _Optional[bool] = ..., pagina: _Optional[int] = ..., por_pagina: _Optional[int] = ...) -> None: ...

class Documento(_message.Message):
    __slots__ = ("id", "tipo", "numero", "serie", "chave", "emissao", "pessoa_nome", "pessoa_cpf_cnpj", "total", "natureza", "natureza_nome", "base", "valor")
    ID_FIELD_NUMBER: _ClassVar[int]
    TIPO_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    SERIE_FIELD_NUMBER: _ClassVar[int]
    CHAVE_FIELD_NUMBER: _ClassVar[int]
    EMISSAO_FIELD_NUMBER: _ClassVar[int]
    PESSOA_NOME_FIELD_NUMBER: _ClassVar[int]
    PESSOA_CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    NATUREZA_FIELD_NUMBER: _ClassVar[int]
    NATUREZA_NOME_FIELD_NUMBER: _ClassVar[int]
    BASE_FIELD_NUMBER: _ClassVar[int]
    VALOR_FIELD_NUMBER: _ClassVar[int]
    id: str
    tipo: str
    numero: str
    serie: str
    chave: str
    emissao: _timestamp_pb2.Timestamp
    pessoa_nome: str
    pessoa_cpf_cnpj: str
    total: float
    natureza: Natureza
    natureza_nome: str
    base: float
    valor: float
    def __init__(self, id: _Optional[str] = ..., tipo: _Optional[str] = ..., numero: _Optional[str] = ..., serie: _Optional[str] = ..., chave: _Optional[str] = ..., emissao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., pessoa_nome: _Optional[str] = ..., pessoa_cpf_cnpj: _Optional[str] = ..., total: _Optional[float] = ..., natureza: _Optional[_Union[Natureza, str]] = ..., natureza_nome: _Optional[str] = ..., base: _Optional[float] = ..., valor: _Optional[float] = ...) -> None: ...

class ListDocumentosResponse(_message.Message):
    __slots__ = ("documentos", "total")
    DOCUMENTOS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    documentos: _containers.RepeatedCompositeFieldContainer[Documento]
    total: int
    def __init__(self, documentos: _Optional[_Iterable[_Union[Documento, _Mapping]]] = ..., total: _Optional[int] = ...) -> None: ...

class ExportaRequest(_message.Message):
    __slots__ = ("competencia",)
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    competencia: str
    def __init__(self, competencia: _Optional[str] = ...) -> None: ...

class ExportaResponse(_message.Message):
    __slots__ = ("nome_arquivo", "conteudo", "content_type")
    NOME_ARQUIVO_FIELD_NUMBER: _ClassVar[int]
    CONTEUDO_FIELD_NUMBER: _ClassVar[int]
    CONTENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    nome_arquivo: str
    conteudo: bytes
    content_type: str
    def __init__(self, nome_arquivo: _Optional[str] = ..., conteudo: _Optional[bytes] = ..., content_type: _Optional[str] = ...) -> None: ...

class ConcluiRequest(_message.Message):
    __slots__ = ("competencia", "observacao")
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    OBSERVACAO_FIELD_NUMBER: _ClassVar[int]
    competencia: str
    observacao: str
    def __init__(self, competencia: _Optional[str] = ..., observacao: _Optional[str] = ...) -> None: ...

class ConcluiResponse(_message.Message):
    __slots__ = ("apuracao",)
    APURACAO_FIELD_NUMBER: _ClassVar[int]
    apuracao: Apuracao
    def __init__(self, apuracao: _Optional[_Union[Apuracao, _Mapping]] = ...) -> None: ...

class ReabreRequest(_message.Message):
    __slots__ = ("competencia",)
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    competencia: str
    def __init__(self, competencia: _Optional[str] = ...) -> None: ...

class ReabreResponse(_message.Message):
    __slots__ = ("apuracao",)
    APURACAO_FIELD_NUMBER: _ClassVar[int]
    apuracao: Apuracao
    def __init__(self, apuracao: _Optional[_Union[Apuracao, _Mapping]] = ...) -> None: ...

class SincronizacaoFisco(_message.Message):
    __slots__ = ("id", "situacao", "situacao_nome", "solicitado_em", "atualizado_em", "falha", "creditos_recebidos", "tiquete")
    ID_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_NOME_FIELD_NUMBER: _ClassVar[int]
    SOLICITADO_EM_FIELD_NUMBER: _ClassVar[int]
    ATUALIZADO_EM_FIELD_NUMBER: _ClassVar[int]
    FALHA_FIELD_NUMBER: _ClassVar[int]
    CREDITOS_RECEBIDOS_FIELD_NUMBER: _ClassVar[int]
    TIQUETE_FIELD_NUMBER: _ClassVar[int]
    id: str
    situacao: SituacaoFisco
    situacao_nome: str
    solicitado_em: _timestamp_pb2.Timestamp
    atualizado_em: _timestamp_pb2.Timestamp
    falha: str
    creditos_recebidos: int
    tiquete: str
    def __init__(self, id: _Optional[str] = ..., situacao: _Optional[_Union[SituacaoFisco, str]] = ..., situacao_nome: _Optional[str] = ..., solicitado_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., atualizado_em: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., falha: _Optional[str] = ..., creditos_recebidos: _Optional[int] = ..., tiquete: _Optional[str] = ...) -> None: ...

class SincronizaFiscoRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SincronizaFiscoResponse(_message.Message):
    __slots__ = ("sincronizacao",)
    SINCRONIZACAO_FIELD_NUMBER: _ClassVar[int]
    sincronizacao: SincronizacaoFisco
    def __init__(self, sincronizacao: _Optional[_Union[SincronizacaoFisco, _Mapping]] = ...) -> None: ...

class CreditoFornecedor(_message.Message):
    __slots__ = ("cpf_cnpj", "nome", "notas", "destacado", "liberado", "pendente", "sem_direito", "notas_sem_retorno", "destacado_sem_retorno")
    CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    NOME_FIELD_NUMBER: _ClassVar[int]
    NOTAS_FIELD_NUMBER: _ClassVar[int]
    DESTACADO_FIELD_NUMBER: _ClassVar[int]
    LIBERADO_FIELD_NUMBER: _ClassVar[int]
    PENDENTE_FIELD_NUMBER: _ClassVar[int]
    SEM_DIREITO_FIELD_NUMBER: _ClassVar[int]
    NOTAS_SEM_RETORNO_FIELD_NUMBER: _ClassVar[int]
    DESTACADO_SEM_RETORNO_FIELD_NUMBER: _ClassVar[int]
    cpf_cnpj: str
    nome: str
    notas: int
    destacado: float
    liberado: float
    pendente: float
    sem_direito: float
    notas_sem_retorno: int
    destacado_sem_retorno: float
    def __init__(self, cpf_cnpj: _Optional[str] = ..., nome: _Optional[str] = ..., notas: _Optional[int] = ..., destacado: _Optional[float] = ..., liberado: _Optional[float] = ..., pendente: _Optional[float] = ..., sem_direito: _Optional[float] = ..., notas_sem_retorno: _Optional[int] = ..., destacado_sem_retorno: _Optional[float] = ...) -> None: ...

class ListCreditosFornecedoresRequest(_message.Message):
    __slots__ = ("competencia",)
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    competencia: str
    def __init__(self, competencia: _Optional[str] = ...) -> None: ...

class ListCreditosFornecedoresResponse(_message.Message):
    __slots__ = ("fornecedores", "sincronizacao")
    FORNECEDORES_FIELD_NUMBER: _ClassVar[int]
    SINCRONIZACAO_FIELD_NUMBER: _ClassVar[int]
    fornecedores: _containers.RepeatedCompositeFieldContainer[CreditoFornecedor]
    sincronizacao: SincronizacaoFisco
    def __init__(self, fornecedores: _Optional[_Iterable[_Union[CreditoFornecedor, _Mapping]]] = ..., sincronizacao: _Optional[_Union[SincronizacaoFisco, _Mapping]] = ...) -> None: ...

class CreditoNota(_message.Message):
    __slots__ = ("id", "numero", "serie", "chave", "emissao", "total", "destacado", "liberado", "pendente", "sem_direito", "situacao", "situacao_nome")
    ID_FIELD_NUMBER: _ClassVar[int]
    NUMERO_FIELD_NUMBER: _ClassVar[int]
    SERIE_FIELD_NUMBER: _ClassVar[int]
    CHAVE_FIELD_NUMBER: _ClassVar[int]
    EMISSAO_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    DESTACADO_FIELD_NUMBER: _ClassVar[int]
    LIBERADO_FIELD_NUMBER: _ClassVar[int]
    PENDENTE_FIELD_NUMBER: _ClassVar[int]
    SEM_DIREITO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_FIELD_NUMBER: _ClassVar[int]
    SITUACAO_NOME_FIELD_NUMBER: _ClassVar[int]
    id: str
    numero: str
    serie: str
    chave: str
    emissao: _timestamp_pb2.Timestamp
    total: float
    destacado: float
    liberado: float
    pendente: float
    sem_direito: float
    situacao: SituacaoCredito
    situacao_nome: str
    def __init__(self, id: _Optional[str] = ..., numero: _Optional[str] = ..., serie: _Optional[str] = ..., chave: _Optional[str] = ..., emissao: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., total: _Optional[float] = ..., destacado: _Optional[float] = ..., liberado: _Optional[float] = ..., pendente: _Optional[float] = ..., sem_direito: _Optional[float] = ..., situacao: _Optional[_Union[SituacaoCredito, str]] = ..., situacao_nome: _Optional[str] = ...) -> None: ...

class ListCreditosNotasRequest(_message.Message):
    __slots__ = ("competencia", "cpf_cnpj")
    COMPETENCIA_FIELD_NUMBER: _ClassVar[int]
    CPF_CNPJ_FIELD_NUMBER: _ClassVar[int]
    competencia: str
    cpf_cnpj: str
    def __init__(self, competencia: _Optional[str] = ..., cpf_cnpj: _Optional[str] = ...) -> None: ...

class ListCreditosNotasResponse(_message.Message):
    __slots__ = ("notas",)
    NOTAS_FIELD_NUMBER: _ClassVar[int]
    notas: _containers.RepeatedCompositeFieldContainer[CreditoNota]
    def __init__(self, notas: _Optional[_Iterable[_Union[CreditoNota, _Mapping]]] = ...) -> None: ...
