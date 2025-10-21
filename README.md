# Analisador Léxico para a Linguagem TONTO

## Alunos
Daniel Rocha Maia e Gabriela de Oliveira Pascoal

## Descrição do Projeto

Este é um analisador léxico desenvolvido para a linguagem **TONTO**, utilizada para criar ontologias OntoUML de forma textual. O projeto foi desenvolvido como trabalho acadêmico para a disciplina de Compiladores.

## Tecnologias Utilizadas

- **Python 3.7+**
- **PLY (Python Lex-Yacc)** - para análise léxica
- **TkInter** - para interface gráfica

## Características da Linguagem TONTO

A linguagem TONTO reconhece os seguintes elementos:

### 1. Estereótipos de Classe (18 tipos)
```
event, situation, process, category, mixin, phaseMixin, roleMixin,
historicalRoleMixin, kind, collective, quantity, quality, mode,
intrinsicMode, extrinsicMode, subkind, phase, role, historicalRole
```

### 2. Estereótipos de Relações (29 tipos)
```
material, derivation, comparative, mediation, characterization,
externalDependence, subCollectionOf, subQualityOf, componentOf,
instantiation, memberOf, termination, participational, participation,
historicalDependence, creation, manifestation, bringsAbout, triggers,
composition, aggregation, inherence, value, formal, constitution
```

### 3. Palavras Reservadas
```
genset, disjoint, complete, general, specifics, where, package,
import, functional-complexes
```

### 4. Símbolos Especiais
```
{ } ( ) [ ] .. <>-- --<> * @ :
```

### 5. Convenções de Nomes

#### Nomes de Classes
- Iniciam com letra **MAIÚSCULA**
- Podem conter letras e sublinhado (_)
- **NÃO podem conter números**
- Exemplos válidos: `Person`, `Child`, `Second_Baptist_Church`
- Exemplos inválidos: `Person123`, `Child2`

#### Nomes de Relações
- Iniciam com letra **minúscula**
- Podem conter letras e sublinhado (_)
- **NÃO podem conter números**
- Exemplos válidos: `has`, `hasParent`, `has_parent`, `isPartOf`
- Exemplos inválidos: `has2`, `parent1`

#### Nomes de Instâncias
- Iniciam com qualquer letra (maiúscula ou minúscula)
- Podem conter sublinhado (_)
- **DEVEM terminar com um número inteiro**
- Exemplos válidos: `Planeta1`, `Planeta2`, `pizza03`, `pizza123`
- Exemplos inválidos: `Planeta`, `pizza`

#### Tipos de Dados Customizados
- Iniciam com letra (maiúscula ou minúscula)
- **NÃO podem conter números**
- **NÃO podem conter sublinhado (_)**
- **DEVEM terminar com "DataType"**
- Exemplos válidos: `CPFDataType`, `PhoneNumberDataType`
- Exemplos inválidos: `CPF_DataType`, `Phone123DataType`

### 6. Tipos de Dados Nativos
```
number, string, boolean, date, time, datetime
```

### 7. Meta-atributos
```
ordered, const, derived, subsets, redefines
```

### 8. Comentários
- Iniciam com `#` e vão até o final da linha

## Como Executar

### Requisitos
```bash
pip install ply
```

### Executar o Analisador
```bash
python main.py
```

Isso abrirá a interface gráfica onde você pode:
1. Digitar ou carregar código TONTO
2. Clicar em "Analisar" para executar a análise léxica
3. Visualizar os resultados em duas formas:
   - **Visão Analítica**: todos os tokens com linha, coluna, tipo e categoria
   - **Tabela de Síntese**: contadores de elementos por categoria
4. Clicar em "Limpar" para resetar

## Funcionalidades do Analisador

### 1. Visão Analítica
A visão analítica mostra cada token encontrado no código com:
- **Linha**: número da linha no código fonte
- **Coluna**: posição do caractere no código fonte
- **Token**: tipo do token identificado
- **Lexema**: o texto literal do token
- **Notificação**: mensagem de erro (se houver) ou "OK"
- **Categoria**: classificação do elemento (Estereótipo de Classe, Palavra Reservada, etc.)

### 2. Tabela de Síntese
A tabela de síntese apresenta estatísticas gerais:
- Quantidade de estereótipos de classes
- Quantidade de estereótipos de relações
- Quantidade de classes definidas pelo usuário
- Quantidade de relações definidas pelo usuário
- Quantidade de palavras reservadas utilizadas
- Quantidade de instâncias (indivíduos)
- Quantidade de meta-atributos
- Quantidade de tipos de dados
- **Quantidade de erros encontrados**

### 3. Tratamento de Erros
O analisador detecta e reporta erros com sugestões:
- **Nome de classe inválido**: quando contém números
- **Nome de relação inválido**: quando contém números
- **Tipo customizado inválido**: quando contém números ou sublinhado
- **Caracteres inválidos**: qualquer caractere não reconhecido pela linguagem

Todos os erros são destacados em **vermelho** na visão analítica.

## Exemplos de Uso

### Exemplo Básico
```tonto
package MyOntology {
    # Definindo uma classe do tipo Kind
    kind Person

    # Definindo uma relação
    material has_parent

    # Instâncias
    Person1
    Person2
}
```

### Exemplo com Genset
```tonto
package LifeCycleOntology {
    kind Person
    phase Child
    phase Adult

    genset PersonLifePhases {
        disjoint
        complete
        general Person
        specifics Child Adult
    }
}
```

### Exemplo com Tipos Customizados
```tonto
package DataTypesExample {
    kind Person

    CPFDataType
    EmailDataType
    PhoneNumberDataType

    where Person has_cpf : CPFDataType
}
```

## Testes

Um arquivo de teste abrangente está disponível em `exemplo_teste.tonto` com:
- Todos os estereótipos de classe
- Todos os estereótipos de relação
- Palavras reservadas
- Símbolos especiais
- Tipos de dados nativos e customizados
- Meta-atributos
- Instâncias
- Comentários
- Exemplos de erros (comentados)

Para testar:
1. Execute `python main.py`
2. Clique em "Arquivo" → "Abrir Arquivo..."
3. Selecione `exemplo_teste.tonto`
4. Clique em "Analisar"

## Interface Gráfica

A interface possui:
- **Área de entrada**: para digitar ou carregar código TONTO
- **Visão analítica**: tabela detalhada de todos os tokens
- **Tabela de síntese**: resumo estatístico da análise
- **Menus**:
  - Arquivo: Abrir, Salvar, Sair
  - Ajuda: Documentação completa da linguagem

## Notas de Implementação

### Ordem de Reconhecimento
A ordem das regras é importante no PLY. O analisador processa na seguinte ordem:
1. Símbolos compostos (`<>--`, `--<>`, `..`)
2. Tipos customizados (terminados em "DataType")
3. Nomes de instâncias (terminados em números)
4. Nomes de classes (iniciam com maiúscula)
5. Nomes de relações (iniciam com minúscula)
6. Palavras reservadas (verificadas dinamicamente)

### Validações
O analisador valida:
- Nomes de classes não podem ter números
- Nomes de relações não podem ter números
- Tipos customizados não podem ter sublinhado ou números (exceto no sufixo "DataType")
- Caracteres inválidos são reportados com sua posição exata

## Referências

- Documentação PLY: https://www.dabeaz.com/ply/
- Exemplos de TONTO: https://github.com/patricioalencar/Compiladores_UFERSA
- Especificação OntoUML
