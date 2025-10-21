import ply.lex as lex
from tkinter import *
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from tkinter import filedialog as fd

# ANALISADOR LÉXICO PARA A LINGUAGEM TONTO
# Desenvolvido para reconhecer elementos de ontologias OntoUML
# Autor: Daniel Rocha Maia e Gabriela de Oliveira Pascoal

# ============================================================================
# ANÁLISE LÉXICA
# ============================================================================

# Estereótipos de classe (18 tipos)
class_stereotypes = {
    'event': 'EVENT',
    'situation': 'SITUATION',
    'process': 'PROCESS',
    'category': 'CATEGORY',
    'mixin': 'MIXIN',
    'phaseMixin': 'PHASEMIXIN',
    'roleMixin': 'ROLEMIXIN',
    'historicalRoleMixin': 'HISTORICALROLEMIXIN',
    'kind': 'KIND',
    'collective': 'COLLECTIVE',
    'quantity': 'QUANTITY',
    'quality': 'QUALITY',
    'mode': 'MODE',
    'intrinsicMode': 'INTRINSICMODE',
    'extrinsicMode': 'EXTRINSICMODE',
    'subkind': 'SUBKIND',
    'phase': 'PHASE',
    'role': 'ROLE',
    'historicalRole': 'HISTORICALROLE'
}

# Estereótipos de relações (29 tipos)
relation_stereotypes = {
    'material': 'MATERIAL',
    'derivation': 'DERIVATION',
    'comparative': 'COMPARATIVE',
    'mediation': 'MEDIATION',
    'characterization': 'CHARACTERIZATION',
    'externalDependence': 'EXTERNALDEPENDENCE',
    'subCollectionOf': 'SUBCOLLECTIONOF',
    'subQualityOf': 'SUBQUALITYOF',
    'componentOf': 'COMPONENTOF',
    'instantiation': 'INSTANTIATION',
    'memberOf': 'MEMBEROF',
    'termination': 'TERMINATION',
    'participational': 'PARTICIPATIONAL',
    'participation': 'PARTICIPATION',
    'historicalDependence': 'HISTORICALDEPENDENCE',
    'creation': 'CREATION',
    'manifestation': 'MANIFESTATION',
    'bringsAbout': 'BRINGSABOUT',
    'triggers': 'TRIGGERS',
    'composition': 'COMPOSITION',
    'aggregation': 'AGGREGATION',
    'inherence': 'INHERENCE',
    'value': 'VALUE',
    'formal': 'FORMAL',
    'constitution': 'CONSTITUTION'
}

# Palavras reservadas
reserved_words = {
    'genset': 'GENSET',
    'disjoint': 'DISJOINT',
    'complete': 'COMPLETE',
    'general': 'GENERAL',
    'specifics': 'SPECIFICS',
    'where': 'WHERE',
    'package': 'PACKAGE',
    'import': 'IMPORT',
    'functional-complexes': 'FUNCTIONAL_COMPLEXES'
}

# Tipos de dados nativos
native_types = {
    'number': 'NUMBER_TYPE',
    'string': 'STRING_TYPE',
    'boolean': 'BOOLEAN_TYPE',
    'date': 'DATE_TYPE',
    'time': 'TIME_TYPE',
    'datetime': 'DATETIME_TYPE'
}

# Meta-atributos
meta_attributes = {
    'ordered': 'ORDERED',
    'const': 'CONST',
    'derived': 'DERIVED',
    'subsets': 'SUBSETS',
    'redefines': 'REDEFINES'
}

# Combinar todos os dicionários de palavras reservadas
reserved = {}
reserved.update(class_stereotypes)
reserved.update(relation_stereotypes)
reserved.update(reserved_words)
reserved.update(native_types)
reserved.update(meta_attributes)

# Lista de tokens
tokens = [
    # Símbolos especiais
    'LBRACE',           # {
    'RBRACE',           # }
    'LPAREN',           # (
    'RPAREN',           # )
    'LBRACKET',         # [
    'RBRACKET',         # ]
    'DOTDOT',           # ..
    'ARROW_LEFT',       # <>--
    'ARROW_RIGHT',      # --<>
    'ASTERISK',         # *
    'AT',               # @
    'COLON',            # :

    # Identificadores
    'CLASS_NAME',       # iniciando com maiúscula
    'RELATION_NAME',    # iniciando com minúscula
    'INSTANCE_NAME',    # terminando com número
    'CUSTOM_DATATYPE',  # terminando com DataType

    # Comentários e espaços
    'COMMENT',

    # Tokens de erro
    'INVALID_CLASS_NAME',
    'INVALID_RELATION_NAME',
    'INVALID_INSTANCE_NAME',
    'INVALID_DATATYPE',
] + list(reserved.values())

# ============================================================================
# REGRAS DE TOKENS SIMPLES
# ============================================================================

# Símbolos especiais (ordem importa - do mais longo para o mais curto)
t_ARROW_LEFT = r'<>--'
t_ARROW_RIGHT = r'--<>'
t_DOTDOT = r'\.\.'
t_LBRACE = r'\{'
t_RBRACE = r'\}'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_LBRACKET = r'\['
t_RBRACKET = r'\]'
t_ASTERISK = r'\*'
t_AT = r'@'
t_COLON = r':'

# Ignorar espaços e tabs
t_ignore = ' \t'

# Comentários
def t_COMMENT(t):
    r'\#.*'
    return t

# ============================================================================
# REGRAS DE TOKENS COMPLEXOS (ordem importa!)
# ============================================================================

# Custom DataType: inicia com letra, sem números, sem sublinhado, termina com "DataType"
def t_CUSTOM_DATATYPE(t):
    r'[a-zA-Z][a-zA-Z]*DataType'
    # Validar que não contém números ou sublinhado
    if '_' in t.value or any(c.isdigit() for c in t.value[:-8]):  # -8 para não checar "DataType"
        t.type = 'INVALID_DATATYPE'
        return t
    return t

# Nome de instância: inicia com letra, pode ter sublinhado, termina com número
def t_INSTANCE_NAME(t):
    r'[a-zA-Z][a-zA-Z_]*[0-9]+'
    return t

# Nome de classe: inicia com maiúscula, seguido por letras ou sublinhado, sem números
def t_CLASS_NAME(t):
    r'[A-Z][a-zA-Z_]*'
    # Validar que não contém números
    if any(c.isdigit() for c in t.value):
        t.type = 'INVALID_CLASS_NAME'
        return t
    # Verificar se é palavra reservada (estereótipo ou tipo nativo)
    t.type = reserved.get(t.value, 'CLASS_NAME')
    return t

# Nome de relação: inicia com minúscula, seguido por letras ou sublinhado, sem números
def t_RELATION_NAME(t):
    r'[a-z][a-zA-Z_]*'
    # Validar que não contém números
    if any(c.isdigit() for c in t.value):
        t.type = 'INVALID_RELATION_NAME'
        return t
    # Verificar se é palavra reservada
    t.type = reserved.get(t.value, 'RELATION_NAME')
    return t

# Rastrear números de linha
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# Tratamento de erros léxicos
erroslexicos = []
def t_error(t):
    erroslexicos.append(t)
    t.lexer.skip(1)

# Iniciar aplicação
Application()
