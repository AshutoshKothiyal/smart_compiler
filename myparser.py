import ply.yacc as yacc
from lexer import tokens

stats = {'syntax':0,'semantic':0}
symbol_table = {}

def reset():
    stats['syntax']=0
    stats['semantic']=0
    symbol_table.clear()

# -------- PROGRAM --------
def p_program(p):
    '''program : function'''

def p_function(p):
    '''function : type ID LPAREN RPAREN LBRACE statements RBRACE'''

# -------- TYPES --------
def p_type(p):
    '''type : INT
            | FLOAT
            | DOUBLE
            | CHAR
            | BOOL
            | VOID'''
    p[0] = p[1]

# -------- STATEMENTS --------
def p_statements(p):
    '''statements : statements statement
                  | statement'''

# -------- DECLARATION --------
def p_declaration(p):
    '''statement : type ID SEMICOLON
                 | type ID LBRACKET NUMBER RBRACKET SEMICOLON'''

    if p[2] in symbol_table:
        print(f"[Line {p.lineno(2)}] Semantic Error: '{p[2]}' already declared")
        stats['semantic'] += 1
    else:
        symbol_table[p[2]] = p[1]

# -------- ASSIGNMENT (TYPE CHECKING HERE) --------
def p_assignment(p):
    '''statement : ID EQUALS expression SEMICOLON'''

    if p[1] not in symbol_table:
        print(f"[Line {p.lineno(1)}] Semantic Error: '{p[1]}' not declared")
        stats['semantic'] += 1
    else:
        var_type = symbol_table[p[1]]
        expr_type = p[3]

        if var_type != expr_type:
            print(f"[Line {p.lineno(1)}] Type Error: cannot assign {expr_type} to {var_type}")
            stats['semantic'] += 1

# -------- ARRAY ASSIGNMENT --------
def p_array_assignment(p):
    '''statement : ID LBRACKET NUMBER RBRACKET EQUALS expression SEMICOLON'''

    if p[1] not in symbol_table:
        print(f"[Line {p.lineno(1)}] Semantic Error: array '{p[1]}' not declared")
        stats['semantic'] += 1

# -------- RETURN --------
def p_return(p):
    '''statement : RETURN expression SEMICOLON
                 | RETURN SEMICOLON'''

# -------- EXPRESSIONS --------
def p_expression(p):
    '''expression : expression PLUS term
                  | expression MINUS term'''

    if p[1] == p[3]:
        p[0] = p[1]
    else:
        p[0] = p[1]  # simple handling

def p_expression_term(p):
    '''expression : term'''
    p[0] = p[1]

def p_term(p):
    '''term : term TIMES factor
            | term DIVIDE factor'''

    if p[1] == p[3]:
        p[0] = p[1]
    else:
        p[0] = p[1]

def p_term_factor(p):
    '''term : factor'''
    p[0] = p[1]

# -------- FACTOR (RETURNS TYPE) --------
def p_factor(p):
    '''factor : ID
              | NUMBER
              | STRING
              | TRUE
              | FALSE
              | ID LBRACKET NUMBER RBRACKET'''

    if len(p) == 2:

        if p.slice[1].type == 'ID':
            if p[1] not in symbol_table:
                print(f"[Line {p.lineno(1)}] Semantic Error: '{p[1]}' not declared")
                stats['semantic'] += 1
                p[0] = 'int'
            else:
                p[0] = symbol_table[p[1]]

        elif p.slice[1].type == 'NUMBER':
            p[0] = 'float' if isinstance(p[1], float) else 'int'

        elif p.slice[1].type == 'STRING':
            p[0] = 'char'

        elif p.slice[1].type in ('TRUE','FALSE'):
            p[0] = 'bool'

    else:
        if p[1] not in symbol_table:
            print(f"[Line {p.lineno(1)}] Semantic Error: array '{p[1]}' not declared")
            stats['semantic'] += 1
        p[0] = symbol_table.get(p[1], 'int')

# -------- ERROR --------
def p_error(p):
    stats['syntax'] += 1

    if p:
        print(f"[Line {p.lineno}] Syntax Error near '{p.value}'")
    else:
        print("Syntax Error at EOF")

    raise SyntaxError

parser = yacc.yacc(write_tables=False)