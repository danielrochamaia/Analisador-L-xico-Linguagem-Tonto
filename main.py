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

# ============================================================================
# INTERFACE GRÁFICA (TkInter)
# ============================================================================

# Função para adicionar saída
def add_lista_saida(t, notificacao, categoria):
    saidas.append((t.lineno, t.lexpos, t.type, t.value, notificacao, categoria))

saidas = []

# Contadores para tabela de síntese
contadores = {
    'classes': 0,
    'relacoes': 0,
    'palavras_reservadas': 0,
    'instancias': 0,
    'meta_atributos': 0,
    'tipos_dados': 0,
    'estereotipos_classe': 0,
    'estereotipos_relacao': 0,
    'erros': 0
}

# Criar janela principal
root = tk.Tk()

class Application():
    def __init__(self):
        self.root = root
        self.tela()
        self.frames_da_tela()
        self.botoes()
        self.menus()
        root.mainloop()

    def limpa_telaentrada(self):
        """Limpa todas as áreas de entrada e saída"""
        self.codigo_entry.delete(1.0, END)
        for i in self.saida.get_children():
            self.saida.delete(i)
        for i in self.sintese.get_children():
            self.sintese.delete(i)
        saidas.clear()
        erroslexicos.clear()
        for key in contadores:
            contadores[key] = 0
        self.frame_1.update()
        self.frame_2.update()
        self.frame_3.update()
        root.update()

    def tela(self):
        """Configurações da janela principal"""
        self.root.title("Analisador Léxico - Linguagem TONTO")
        self.root.configure(background="white")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        self.root.minsize(width=900, height=600)

    def frames_da_tela(self):
        """Cria os frames da interface"""
        # Frame 1: Entrada de código
        self.frame_1 = Frame(self.root, bd=4, bg="#DCDCDC",
                            highlightbackground="grey", highlightthickness=3)
        self.frame_1.place(relx=0.02, rely=0.07, relwidth=0.96, relheight=0.30)

        # Frame 2: Visão analítica (tokens detalhados)
        self.frame_2 = Frame(self.root, bd=4, bg="#DCDCDC",
                            highlightbackground="grey", highlightthickness=3)
        self.frame_2.place(relx=0.02, rely=0.42, relwidth=0.96, relheight=0.30)

        # Frame 3: Tabela de síntese
        self.frame_3 = Frame(self.root, bd=4, bg="#DCDCDC",
                            highlightbackground="grey", highlightthickness=3)
        self.frame_3.place(relx=0.02, rely=0.77, relwidth=0.96, relheight=0.18)

    def chama_analisador(self):
        """Executa a análise léxica"""
        # Limpar saídas anteriores
        saidas.clear()
        erroslexicos.clear()
        for key in contadores:
            contadores[key] = 0

        # Configurar tabela de visão analítica
        columns = ('linha', 'coluna', 'token', 'lexema', 'notificacao', 'categoria')
        self.saida = ttk.Treeview(self.frame_2, height=10, columns=columns, show='headings')
        self.saida.heading("linha", text='Linha')
        self.saida.heading("coluna", text='Coluna')
        self.saida.heading("token", text='Token')
        self.saida.heading("lexema", text='Lexema')
        self.saida.heading("notificacao", text='Status')
        self.saida.heading("categoria", text='Categoria')

        self.saida.column("linha", width=50)
        self.saida.column("coluna", width=50)
        self.saida.column("token", width=150)
        self.saida.column("lexema", width=150)
        self.saida.column("notificacao", width=200)
        self.saida.column("categoria", width=150)

        # Obter código fonte
        data = self.codigo_entry.get(1.0, "end-1c")

        # Criar lexer e processar
        lexer = lex.lex()
        lexer.input(data)

        # Tokenizar a entrada
        for tok in lexer:
            categoria = ""
            notificacao = ""

            # Classificar o token
            if tok.type in class_stereotypes.values():
                categoria = "Estereótipo de Classe"
                notificacao = "OK"
                contadores['estereotipos_classe'] += 1

            elif tok.type in relation_stereotypes.values():
                categoria = "Estereótipo de Relação"
                notificacao = "OK"
                contadores['estereotipos_relacao'] += 1

            elif tok.type in reserved_words.values():
                categoria = "Palavra Reservada"
                notificacao = "OK"
                contadores['palavras_reservadas'] += 1

            elif tok.type in native_types.values():
                categoria = "Tipo de Dado Nativo"
                notificacao = "OK"
                contadores['tipos_dados'] += 1

            elif tok.type in meta_attributes.values():
                categoria = "Meta-atributo"
                notificacao = "OK"
                contadores['meta_atributos'] += 1

            elif tok.type == 'CLASS_NAME':
                categoria = "Nome de Classe"
                notificacao = "OK"
                contadores['classes'] += 1

            elif tok.type == 'RELATION_NAME':
                categoria = "Nome de Relação"
                notificacao = "OK"
                contadores['relacoes'] += 1

            elif tok.type == 'INSTANCE_NAME':
                categoria = "Nome de Instância"
                notificacao = "OK"
                contadores['instancias'] += 1

            elif tok.type == 'CUSTOM_DATATYPE':
                categoria = "Tipo de Dado Customizado"
                notificacao = "OK"
                contadores['tipos_dados'] += 1

            elif tok.type == 'INVALID_CLASS_NAME':
                categoria = "Erro"
                notificacao = "Nome de classe inválido: não deve conter números"
                contadores['erros'] += 1

            elif tok.type == 'INVALID_RELATION_NAME':
                categoria = "Erro"
                notificacao = "Nome de relação inválido: não deve conter números"
                contadores['erros'] += 1

            elif tok.type == 'INVALID_INSTANCE_NAME':
                categoria = "Erro"
                notificacao = "Nome de instância inválido"
                contadores['erros'] += 1

            elif tok.type == 'INVALID_DATATYPE':
                categoria = "Erro"
                notificacao = "Tipo customizado inválido: não deve conter números ou sublinhado (exceto antes de DataType)"
                contadores['erros'] += 1

            elif tok.type == 'COMMENT':
                categoria = "Comentário"
                notificacao = "OK"

            else:
                categoria = "Símbolo Especial"
                notificacao = "OK"

            add_lista_saida(tok, notificacao, categoria)

        # Processar erros léxicos
        for tok in erroslexicos:
            add_lista_saida(tok, f"Caractere inválido: '{tok.value[0]}'", "Erro")
            contadores['erros'] += 1

        # Inserir tokens na tabela
        for retorno in saidas:
            tag = 'erro' if retorno[5] == "Erro" else ''
            self.saida.insert('', tk.END, values=retorno, tags=(tag,))

        # Configurar cor para erros
        self.saida.tag_configure('erro', background='#ffcccc')

        # Adicionar mensagem final
        if contadores['erros'] == 0:
            self.saida.insert('', tk.END,
                values=("", "", "", "", "Análise Léxica Concluída sem Erros", "Sucesso"))
        else:
            self.saida.insert('', tk.END,
                values=("", "", "", "", f"Análise Léxica Concluída com {contadores['erros']} erro(s)", "Erro"),
                tags=('erro',))

        self.saida.place(relx=0.001, rely=0.01, relwidth=0.980, relheight=0.95)

        # Scrollbar para visão analítica
        self.scrollAnalise = ttk.Scrollbar(self.frame_2, orient='vertical',
                                          command=self.saida.yview)
        self.scrollAnalise.place(relx=0.981, rely=0.01, relwidth=0.018, relheight=0.95)
        self.saida['yscrollcommand'] = self.scrollAnalise.set

        # ====================================================================
        # TABELA DE SÍNTESE
        # ====================================================================
        columns_sintese = ('categoria', 'quantidade')
        self.sintese = ttk.Treeview(self.frame_3, height=9, columns=columns_sintese, show='headings')
        self.sintese.heading("categoria", text='Categoria')
        self.sintese.heading("quantidade", text='Quantidade')

        self.sintese.column("categoria", width=400)
        self.sintese.column("quantidade", width=150)

        # Inserir dados de síntese
        self.sintese.insert('', tk.END, values=("Estereótipos de Classes", contadores['estereotipos_classe']))
        self.sintese.insert('', tk.END, values=("Estereótipos de Relações", contadores['estereotipos_relacao']))
        self.sintese.insert('', tk.END, values=("Nomes de Classes Definidas", contadores['classes']))
        self.sintese.insert('', tk.END, values=("Nomes de Relações Definidas", contadores['relacoes']))
        self.sintese.insert('', tk.END, values=("Palavras Reservadas", contadores['palavras_reservadas']))
        self.sintese.insert('', tk.END, values=("Instâncias (Indivíduos)", contadores['instancias']))
        self.sintese.insert('', tk.END, values=("Meta-atributos", contadores['meta_atributos']))
        self.sintese.insert('', tk.END, values=("Tipos de Dados", contadores['tipos_dados']))
        self.sintese.insert('', tk.END, values=("Erros Encontrados", contadores['erros']))

        self.sintese.place(relx=0.001, rely=0.01, relwidth=0.999, relheight=0.95)

    def botoes(self):
        """Cria os botões da interface"""
        # Botão limpar
        self.bt_limpar = Button(text="Limpar", bd=2, bg="#FF6347",
                               font=('Arial', 11), command=self.limpa_telaentrada)
        self.bt_limpar.place(relx=0.74, rely=0.96, relwidth=0.1, relheight=0.03)

        # Botão executar
        self.bt_executar = Button(text="Analisar", bd=2, bg="lightgreen",
                                 font=('Arial', 11), command=self.chama_analisador)
        self.bt_executar.place(relx=0.85, rely=0.96, relwidth=0.1, relheight=0.03)

        # Label do código fonte
        self.lb_codigo = Label(text="Código Fonte TONTO", bg="white", font=('Arial', 12, 'bold'))
        self.lb_codigo.place(relx=0.001, rely=0.001, relwidth=0.3, relheight=0.06)

        # Label da análise léxica (visão analítica)
        self.lb_analise = Label(text="Visão Analítica - Tokens Detalhados",
                               bg="white", font=('Arial', 12, 'bold'))
        self.lb_analise.place(relx=0.001, rely=0.38, relwidth=0.35, relheight=0.04)

        # Label da tabela de síntese
        self.lb_sintese = Label(text="Tabela de Síntese", bg="white", font=('Arial', 12, 'bold'))
        self.lb_sintese.place(relx=0.001, rely=0.73, relwidth=0.2, relheight=0.04)

        # Área de texto para código
        self.codigo_entry = tk.Text(self.frame_1, font=('Courier New', 10))
        self.codigo_entry.place(relx=0.001, rely=0.001, relwidth=0.980, relheight=0.995)

        # Scrollbar para código
        self.scroll_bar = ttk.Scrollbar(self.frame_1, orient='vertical',
                                       command=self.codigo_entry.yview)
        self.scroll_bar.place(relx=0.981, rely=0.001, relwidth=0.018, relheight=0.995)
        self.codigo_entry['yscrollcommand'] = self.scroll_bar.set

    def menus(self):
        """Cria o menu da aplicação"""
        menubar = Menu(self.root)
        self.root.config(menu=menubar)
        filemenu = Menu(menubar, tearoff=0)
        helpmenu = Menu(menubar, tearoff=0)

        def Quit():
            self.root.destroy()

        def onOpen():
            tf = fd.askopenfilename(
                title="Abrir arquivo TONTO",
                filetypes=(("Arquivos TONTO", "*.tonto"), ("Arquivos de texto", "*.txt"), ("Todos os arquivos", "*.*"))
            )
            if tf:
                with open(tf, 'r', encoding='utf-8') as file:
                    entrada = file.read()
                    self.codigo_entry.delete(1.0, END)
                    self.codigo_entry.insert(END, entrada)

        def onSave():
            files = filedialog.asksaveasfile(mode='w', defaultextension=".tonto",
                filetypes=(("Arquivos TONTO", "*.tonto"), ("Arquivos de texto", "*.txt"), ("Todos os arquivos", "*.*")))
            if files:
                t = self.codigo_entry.get(1.0, END)
                files.write(t.rstrip())
                files.close()

        def mostrar_ajuda():
            """Mostra janela de ajuda com informações da linguagem"""
            helpWindow = Toplevel(root)
            helpWindow.title("Ajuda - Linguagem TONTO")
            helpWindow.geometry("800x600")
            helpWindow.configure(background="white")

            # Frame com scrollbar
            frame = Frame(helpWindow, bg="white")
            frame.pack(fill=BOTH, expand=True)

            scrollbar = Scrollbar(frame)
            scrollbar.pack(side=RIGHT, fill=Y)

            text = Text(frame, wrap=WORD, yscrollcommand=scrollbar.set,
                       font=('Arial', 10), bg="white", padx=10, pady=10)
            text.pack(side=LEFT, fill=BOTH, expand=True)
            scrollbar.config(command=text.yview)

            help_text = """
ANALISADOR LÉXICO - LINGUAGEM TONTO
=====================================

A linguagem TONTO é utilizada para criar ontologias OntoUML de forma textual.

ESTEREÓTIPOS DE CLASSE (18 tipos):
- event, situation, process, category, mixin, phaseMixin, roleMixin
- historicalRoleMixin, kind, collective, quantity, quality, mode
- intrinsicMode, extrinsicMode, subkind, phase, role, historicalRole

ESTEREÓTIPOS DE RELAÇÕES (29 tipos):
- material, derivation, comparative, mediation, characterization
- externalDependence, subCollectionOf, subQualityOf, componentOf
- instantiation, memberOf, termination, participational, participation
- historicalDependence, creation, manifestation, bringsAbout, triggers
- composition, aggregation, inherence, value, formal, constitution

PALAVRAS RESERVADAS:
- genset, disjoint, complete, general, specifics, where, package, import
- functional-complexes

SÍMBOLOS ESPECIAIS:
- { } ( ) [ ] .. <>-- --<> * @ :

CONVENÇÕES DE NOMES:

1. Classes: iniciam com MAIÚSCULA, podem conter letras e sublinhado, SEM números
   Exemplos: Person, Child, Second_Baptist_Church

2. Relações: iniciam com minúscula, podem conter letras e sublinhado, SEM números
   Exemplos: has, hasParent, has_parent, isPartOf

3. Instâncias: iniciam com qualquer letra, podem ter sublinhado, TERMINAM com número
   Exemplos: Planeta1, Planeta2, pizza03, pizza123

4. Tipos Customizados: iniciam com letra, SEM números, SEM sublinhado, terminam com "DataType"
   Exemplos: CPFDataType, PhoneNumberDataType

TIPOS DE DADOS NATIVOS:
- number, string, boolean, date, time, datetime

META-ATRIBUTOS:
- ordered, const, derived, subsets, redefines

COMENTÁRIOS:
- Iniciam com # e vão até o final da linha

EXEMPLO DE CÓDIGO TONTO:
-------------------------
package MyOntology {
    # Definição de uma classe do tipo Kind
    kind Person

    # Definição de relações
    material has_parent
    characterization has_age

    # Instâncias
    Person1
    Person2
}
            """

            text.insert(1.0, help_text)
            text.config(state=DISABLED)

        menubar.add_cascade(label="Arquivo", menu=filemenu)
        menubar.add_cascade(label="Ajuda", menu=helpmenu)

        filemenu.add_command(label="Abrir Arquivo...", command=onOpen)
        filemenu.add_command(label="Salvar Como...", command=onSave)
        filemenu.add_separator()
        filemenu.add_command(label="Sair", command=Quit)

        helpmenu.add_command(label="Documentação TONTO", command=mostrar_ajuda)

# Iniciar aplicação
Application()
