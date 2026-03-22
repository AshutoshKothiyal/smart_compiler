import ply.lex as lex

tokens = (
    'ID','NUMBER','STRING',
    'PLUS','MINUS','TIMES','DIVIDE',
    'LPAREN','RPAREN','LBRACE','RBRACE',
    'LBRACKET','RBRACKET',
    'SEMICOLON','EQUALS',

    'INT','FLOAT','DOUBLE','CHAR','BOOL','VOID',
    'RETURN','TRUE','FALSE'
)

t_PLUS = r'\+'
t_MINUS = r'-'
t_TIMES = r'\*'
t_DIVIDE = r'/'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_LBRACE = r'\{'
t_RBRACE = r'\}'
t_LBRACKET = r'\['
t_RBRACKET = r'\]'
t_EQUALS = r'='
t_SEMICOLON = r';'

t_ignore = ' \t'

lex_errors = 0
lex_error_chars = set()

reserved = {
    'int':'INT','float':'FLOAT','double':'DOUBLE',
    'char':'CHAR','bool':'BOOL','void':'VOID',
    'return':'RETURN','true':'TRUE','false':'FALSE'
}

def t_COMMENT(t):
    r'//.*'
    pass

def t_STRING(t):
    r'\".*?\"'
    return t

def t_ID(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    t.type = reserved.get(t.value,'ID')
    return t

def t_NUMBER(t):
    r'\d+(\.\d+)?'
    t.value = float(t.value) if '.' in t.value else int(t.value)
    return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    global lex_errors

    if t.value[0] not in lex_error_chars:
        print(f"[Line {t.lineno}] Lexical Error: '{t.value[0]}'")
        lex_errors += 1
        lex_error_chars.add(t.value[0])

    t.lexer.skip(1)

lexer = lex.lex()