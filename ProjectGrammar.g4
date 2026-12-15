grammar ProjectGrammar;

program : funcList;

funcList : funcDef+;

funcDef : dataType ID '(' paramList ')' codeBlock;

paramList : param (',' param)* | ;

param : dataType ID;

codeBlock : '{' stmtList '}';

stmtList : stmt*;

stmt : ';' | codeBlock | dataType varList ';' | ID '=' expr ';' | ID '++' ';' | ID '--' ';' | 'return' ';' | 'return' expr ';' | 'while' '(' expr ')' stmt | 'if' '(' expr ')' stmt ('else' stmt)? | expr ';';


expr : unop expr
     | expr binop=('*' | '/' | '%') expr
     | expr binop=('+' | '-') expr
     | expr binop=('<' | '<=' | '>' | '>=') expr
     | expr binop=('==' | '!=') expr
     | expr '&&' expr
     | expr '||' expr
     | '(' expr ')'
     | ID '(' args ')'
     | NUMBER
     | ID
     | 'true'
     | 'false'
     | STRINGLIT;

args : expr (',' expr)* | ;

unop : '-' | '!'; // + is unary ?


varList : var (',' var)* | ;

var : ID | ID '=' expr;

dataType : 'int' | 'double' | 'boolean' | 'void';

ID : [a-zA-Z_][a-zA-Z0-9_]*;

NUMBER :  SCIENTIFIC | DOUBLE | INTEGER ;
INTEGER : ('0' | [1-9] [0-9]*);
DOUBLE : INTEGER '.' ( '0' |INTEGER)*;

SCIENTIFIC : (INTEGER | DOUBLE) [eE] [+-]? INTEGER;

STRINGLIT : '"' .*? '"';

COMMENT : '//' ~[\r\n]* -> skip;

MULTI_COMMENT : '/*' .*? '*/' -> skip;

WS : [ \t\r\n]+ -> skip;