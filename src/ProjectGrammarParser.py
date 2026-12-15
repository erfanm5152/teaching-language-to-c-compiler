# Generated from ProjectGrammar.g4 by ANTLR 4.13.1
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,44,218,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,1,0,1,0,1,1,4,1,38,8,1,11,1,12,1,39,
        1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,3,1,3,1,3,5,3,52,8,3,10,3,12,3,55,
        9,3,1,3,3,3,58,8,3,1,4,1,4,1,4,1,5,1,5,1,5,1,5,1,6,5,6,68,8,6,10,
        6,12,6,71,9,6,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,
        7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,
        7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,3,7,109,8,7,1,7,1,7,1,7,3,7,114,8,
        7,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,
        8,1,8,1,8,3,8,134,8,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,
        8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,5,8,154,8,8,10,8,12,8,157,9,8,1,9,
        1,9,1,9,5,9,162,8,9,10,9,12,9,165,9,9,1,9,3,9,168,8,9,1,10,1,10,
        1,11,1,11,1,11,5,11,175,8,11,10,11,12,11,178,9,11,1,11,3,11,181,
        8,11,1,12,1,12,1,12,1,12,3,12,187,8,12,1,13,1,13,1,13,1,13,1,13,
        1,13,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,3,14,204,8,14,
        1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,3,15,214,8,15,1,16,1,16,
        1,16,0,1,16,17,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,0,6,
        1,0,14,16,1,0,17,18,1,0,19,22,1,0,23,24,2,0,18,18,29,29,1,0,31,34,
        238,0,34,1,0,0,0,2,37,1,0,0,0,4,41,1,0,0,0,6,57,1,0,0,0,8,59,1,0,
        0,0,10,62,1,0,0,0,12,69,1,0,0,0,14,113,1,0,0,0,16,133,1,0,0,0,18,
        167,1,0,0,0,20,169,1,0,0,0,22,180,1,0,0,0,24,186,1,0,0,0,26,188,
        1,0,0,0,28,203,1,0,0,0,30,213,1,0,0,0,32,215,1,0,0,0,34,35,3,2,1,
        0,35,1,1,0,0,0,36,38,3,4,2,0,37,36,1,0,0,0,38,39,1,0,0,0,39,37,1,
        0,0,0,39,40,1,0,0,0,40,3,1,0,0,0,41,42,3,32,16,0,42,43,5,36,0,0,
        43,44,5,1,0,0,44,45,3,6,3,0,45,46,5,2,0,0,46,47,3,10,5,0,47,5,1,
        0,0,0,48,53,3,8,4,0,49,50,5,3,0,0,50,52,3,8,4,0,51,49,1,0,0,0,52,
        55,1,0,0,0,53,51,1,0,0,0,53,54,1,0,0,0,54,58,1,0,0,0,55,53,1,0,0,
        0,56,58,1,0,0,0,57,48,1,0,0,0,57,56,1,0,0,0,58,7,1,0,0,0,59,60,3,
        32,16,0,60,61,5,36,0,0,61,9,1,0,0,0,62,63,5,4,0,0,63,64,3,12,6,0,
        64,65,5,5,0,0,65,11,1,0,0,0,66,68,3,14,7,0,67,66,1,0,0,0,68,71,1,
        0,0,0,69,67,1,0,0,0,69,70,1,0,0,0,70,13,1,0,0,0,71,69,1,0,0,0,72,
        114,5,6,0,0,73,114,3,10,5,0,74,75,3,32,16,0,75,76,3,22,11,0,76,77,
        5,6,0,0,77,114,1,0,0,0,78,79,5,36,0,0,79,80,5,7,0,0,80,81,3,16,8,
        0,81,82,5,6,0,0,82,114,1,0,0,0,83,84,5,36,0,0,84,85,5,8,0,0,85,114,
        5,6,0,0,86,87,5,36,0,0,87,88,5,9,0,0,88,114,5,6,0,0,89,90,5,10,0,
        0,90,114,5,6,0,0,91,92,5,10,0,0,92,93,3,16,8,0,93,94,5,6,0,0,94,
        114,1,0,0,0,95,96,5,11,0,0,96,97,5,1,0,0,97,98,3,16,8,0,98,99,5,
        2,0,0,99,100,3,14,7,0,100,114,1,0,0,0,101,102,5,12,0,0,102,103,5,
        1,0,0,103,104,3,16,8,0,104,105,5,2,0,0,105,108,3,14,7,0,106,107,
        5,13,0,0,107,109,3,14,7,0,108,106,1,0,0,0,108,109,1,0,0,0,109,114,
        1,0,0,0,110,111,3,16,8,0,111,112,5,6,0,0,112,114,1,0,0,0,113,72,
        1,0,0,0,113,73,1,0,0,0,113,74,1,0,0,0,113,78,1,0,0,0,113,83,1,0,
        0,0,113,86,1,0,0,0,113,89,1,0,0,0,113,91,1,0,0,0,113,95,1,0,0,0,
        113,101,1,0,0,0,113,110,1,0,0,0,114,15,1,0,0,0,115,116,6,8,-1,0,
        116,117,3,20,10,0,117,118,3,16,8,14,118,134,1,0,0,0,119,120,5,1,
        0,0,120,121,3,16,8,0,121,122,5,2,0,0,122,134,1,0,0,0,123,124,5,36,
        0,0,124,125,5,1,0,0,125,126,3,18,9,0,126,127,5,2,0,0,127,134,1,0,
        0,0,128,134,5,37,0,0,129,134,5,36,0,0,130,134,5,27,0,0,131,134,5,
        28,0,0,132,134,5,41,0,0,133,115,1,0,0,0,133,119,1,0,0,0,133,123,
        1,0,0,0,133,128,1,0,0,0,133,129,1,0,0,0,133,130,1,0,0,0,133,131,
        1,0,0,0,133,132,1,0,0,0,134,155,1,0,0,0,135,136,10,13,0,0,136,137,
        7,0,0,0,137,154,3,16,8,14,138,139,10,12,0,0,139,140,7,1,0,0,140,
        154,3,16,8,13,141,142,10,11,0,0,142,143,7,2,0,0,143,154,3,16,8,12,
        144,145,10,10,0,0,145,146,7,3,0,0,146,154,3,16,8,11,147,148,10,9,
        0,0,148,149,5,25,0,0,149,154,3,16,8,10,150,151,10,8,0,0,151,152,
        5,26,0,0,152,154,3,16,8,9,153,135,1,0,0,0,153,138,1,0,0,0,153,141,
        1,0,0,0,153,144,1,0,0,0,153,147,1,0,0,0,153,150,1,0,0,0,154,157,
        1,0,0,0,155,153,1,0,0,0,155,156,1,0,0,0,156,17,1,0,0,0,157,155,1,
        0,0,0,158,163,3,16,8,0,159,160,5,3,0,0,160,162,3,16,8,0,161,159,
        1,0,0,0,162,165,1,0,0,0,163,161,1,0,0,0,163,164,1,0,0,0,164,168,
        1,0,0,0,165,163,1,0,0,0,166,168,1,0,0,0,167,158,1,0,0,0,167,166,
        1,0,0,0,168,19,1,0,0,0,169,170,7,4,0,0,170,21,1,0,0,0,171,176,3,
        24,12,0,172,173,5,3,0,0,173,175,3,24,12,0,174,172,1,0,0,0,175,178,
        1,0,0,0,176,174,1,0,0,0,176,177,1,0,0,0,177,181,1,0,0,0,178,176,
        1,0,0,0,179,181,1,0,0,0,180,171,1,0,0,0,180,179,1,0,0,0,181,23,1,
        0,0,0,182,187,5,36,0,0,183,184,5,36,0,0,184,185,5,7,0,0,185,187,
        3,16,8,0,186,182,1,0,0,0,186,183,1,0,0,0,187,25,1,0,0,0,188,189,
        5,30,0,0,189,190,5,1,0,0,190,191,3,16,8,0,191,192,5,2,0,0,192,193,
        3,14,7,0,193,27,1,0,0,0,194,195,3,32,16,0,195,196,5,36,0,0,196,197,
        5,7,0,0,197,198,3,16,8,0,198,204,1,0,0,0,199,200,5,36,0,0,200,201,
        5,7,0,0,201,204,3,16,8,0,202,204,1,0,0,0,203,194,1,0,0,0,203,199,
        1,0,0,0,203,202,1,0,0,0,204,29,1,0,0,0,205,206,5,36,0,0,206,207,
        5,7,0,0,207,214,3,16,8,0,208,209,5,36,0,0,209,214,5,8,0,0,210,211,
        5,36,0,0,211,214,5,9,0,0,212,214,1,0,0,0,213,205,1,0,0,0,213,208,
        1,0,0,0,213,210,1,0,0,0,213,212,1,0,0,0,214,31,1,0,0,0,215,216,7,
        5,0,0,216,33,1,0,0,0,16,39,53,57,69,108,113,133,153,155,163,167,
        176,180,186,203,213
    ]

class ProjectGrammarParser ( Parser ):

    grammarFileName = "ProjectGrammar.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'('", "')'", "','", "'{'", "'}'", "';'", 
                     "'='", "'++'", "'--'", "'return'", "'while'", "'if'", 
                     "'else'", "'*'", "'/'", "'%'", "'+'", "'-'", "'<'", 
                     "'<='", "'>'", "'>='", "'=='", "'!='", "'&&'", "'||'", 
                     "'true'", "'false'", "'!'", "'loop'", "'int'", "'double'", 
                     "'boolean'", "'void'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "KEYWORD", 
                      "ID", "NUMBER", "INTEGER", "DOUBLE", "SCIENTIFIC", 
                      "STRINGLIT", "COMMENT", "MULTI_COMMENT", "WS" ]

    RULE_program = 0
    RULE_funcList = 1
    RULE_funcDef = 2
    RULE_paramList = 3
    RULE_param = 4
    RULE_codeBlock = 5
    RULE_stmtList = 6
    RULE_stmt = 7
    RULE_expr = 8
    RULE_args = 9
    RULE_unop = 10
    RULE_varList = 11
    RULE_var = 12
    RULE_loopStmt = 13
    RULE_initStmt = 14
    RULE_postStmt = 15
    RULE_dataType = 16

    ruleNames =  [ "program", "funcList", "funcDef", "paramList", "param", 
                   "codeBlock", "stmtList", "stmt", "expr", "args", "unop", 
                   "varList", "var", "loopStmt", "initStmt", "postStmt", 
                   "dataType" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    T__14=15
    T__15=16
    T__16=17
    T__17=18
    T__18=19
    T__19=20
    T__20=21
    T__21=22
    T__22=23
    T__23=24
    T__24=25
    T__25=26
    T__26=27
    T__27=28
    T__28=29
    T__29=30
    T__30=31
    T__31=32
    T__32=33
    T__33=34
    KEYWORD=35
    ID=36
    NUMBER=37
    INTEGER=38
    DOUBLE=39
    SCIENTIFIC=40
    STRINGLIT=41
    COMMENT=42
    MULTI_COMMENT=43
    WS=44

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def funcList(self):
            return self.getTypedRuleContext(ProjectGrammarParser.FuncListContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)




    def program(self):

        localctx = ProjectGrammarParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 34
            self.funcList()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FuncListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def funcDef(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.FuncDefContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.FuncDefContext,i)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_funcList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFuncList" ):
                listener.enterFuncList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFuncList" ):
                listener.exitFuncList(self)




    def funcList(self):

        localctx = ProjectGrammarParser.FuncListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_funcList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 37 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 36
                self.funcDef()
                self.state = 39 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 32212254720) != 0)):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FuncDefContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def dataType(self):
            return self.getTypedRuleContext(ProjectGrammarParser.DataTypeContext,0)


        def ID(self):
            return self.getToken(ProjectGrammarParser.ID, 0)

        def paramList(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ParamListContext,0)


        def codeBlock(self):
            return self.getTypedRuleContext(ProjectGrammarParser.CodeBlockContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_funcDef

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFuncDef" ):
                listener.enterFuncDef(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFuncDef" ):
                listener.exitFuncDef(self)




    def funcDef(self):

        localctx = ProjectGrammarParser.FuncDefContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_funcDef)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 41
            self.dataType()
            self.state = 42
            self.match(ProjectGrammarParser.ID)
            self.state = 43
            self.match(ProjectGrammarParser.T__0)
            self.state = 44
            self.paramList()
            self.state = 45
            self.match(ProjectGrammarParser.T__1)
            self.state = 46
            self.codeBlock()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def param(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.ParamContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.ParamContext,i)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_paramList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParamList" ):
                listener.enterParamList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParamList" ):
                listener.exitParamList(self)




    def paramList(self):

        localctx = ProjectGrammarParser.ParamListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_paramList)
        self._la = 0 # Token type
        try:
            self.state = 57
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [31, 32, 33, 34]:
                self.enterOuterAlt(localctx, 1)
                self.state = 48
                self.param()
                self.state = 53
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==3:
                    self.state = 49
                    self.match(ProjectGrammarParser.T__2)
                    self.state = 50
                    self.param()
                    self.state = 55
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            elif token in [2]:
                self.enterOuterAlt(localctx, 2)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def dataType(self):
            return self.getTypedRuleContext(ProjectGrammarParser.DataTypeContext,0)


        def ID(self):
            return self.getToken(ProjectGrammarParser.ID, 0)

        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_param

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParam" ):
                listener.enterParam(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParam" ):
                listener.exitParam(self)




    def param(self):

        localctx = ProjectGrammarParser.ParamContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_param)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 59
            self.dataType()
            self.state = 60
            self.match(ProjectGrammarParser.ID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CodeBlockContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def stmtList(self):
            return self.getTypedRuleContext(ProjectGrammarParser.StmtListContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_codeBlock

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCodeBlock" ):
                listener.enterCodeBlock(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCodeBlock" ):
                listener.exitCodeBlock(self)




    def codeBlock(self):

        localctx = ProjectGrammarParser.CodeBlockContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_codeBlock)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 62
            self.match(ProjectGrammarParser.T__3)
            self.state = 63
            self.stmtList()
            self.state = 64
            self.match(ProjectGrammarParser.T__4)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StmtListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.StmtContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.StmtContext,i)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_stmtList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStmtList" ):
                listener.enterStmtList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStmtList" ):
                listener.exitStmtList(self)




    def stmtList(self):

        localctx = ProjectGrammarParser.StmtListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_stmtList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 69
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 2438333733970) != 0):
                self.state = 66
                self.stmt()
                self.state = 71
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def codeBlock(self):
            return self.getTypedRuleContext(ProjectGrammarParser.CodeBlockContext,0)


        def dataType(self):
            return self.getTypedRuleContext(ProjectGrammarParser.DataTypeContext,0)


        def varList(self):
            return self.getTypedRuleContext(ProjectGrammarParser.VarListContext,0)


        def ID(self):
            return self.getToken(ProjectGrammarParser.ID, 0)

        def expr(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ExprContext,0)


        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.StmtContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.StmtContext,i)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_stmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStmt" ):
                listener.enterStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStmt" ):
                listener.exitStmt(self)




    def stmt(self):

        localctx = ProjectGrammarParser.StmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_stmt)
        try:
            self.state = 113
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 72
                self.match(ProjectGrammarParser.T__5)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 73
                self.codeBlock()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 74
                self.dataType()
                self.state = 75
                self.varList()
                self.state = 76
                self.match(ProjectGrammarParser.T__5)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 78
                self.match(ProjectGrammarParser.ID)
                self.state = 79
                self.match(ProjectGrammarParser.T__6)
                self.state = 80
                self.expr(0)
                self.state = 81
                self.match(ProjectGrammarParser.T__5)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 83
                self.match(ProjectGrammarParser.ID)
                self.state = 84
                self.match(ProjectGrammarParser.T__7)
                self.state = 85
                self.match(ProjectGrammarParser.T__5)
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 86
                self.match(ProjectGrammarParser.ID)
                self.state = 87
                self.match(ProjectGrammarParser.T__8)
                self.state = 88
                self.match(ProjectGrammarParser.T__5)
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 89
                self.match(ProjectGrammarParser.T__9)
                self.state = 90
                self.match(ProjectGrammarParser.T__5)
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 91
                self.match(ProjectGrammarParser.T__9)
                self.state = 92
                self.expr(0)
                self.state = 93
                self.match(ProjectGrammarParser.T__5)
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 95
                self.match(ProjectGrammarParser.T__10)
                self.state = 96
                self.match(ProjectGrammarParser.T__0)
                self.state = 97
                self.expr(0)
                self.state = 98
                self.match(ProjectGrammarParser.T__1)
                self.state = 99
                self.stmt()
                pass

            elif la_ == 10:
                self.enterOuterAlt(localctx, 10)
                self.state = 101
                self.match(ProjectGrammarParser.T__11)
                self.state = 102
                self.match(ProjectGrammarParser.T__0)
                self.state = 103
                self.expr(0)
                self.state = 104
                self.match(ProjectGrammarParser.T__1)
                self.state = 105
                self.stmt()
                self.state = 108
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,4,self._ctx)
                if la_ == 1:
                    self.state = 106
                    self.match(ProjectGrammarParser.T__12)
                    self.state = 107
                    self.stmt()


                pass

            elif la_ == 11:
                self.enterOuterAlt(localctx, 11)
                self.state = 110
                self.expr(0)
                self.state = 111
                self.match(ProjectGrammarParser.T__5)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.binop = None # Token

        def unop(self):
            return self.getTypedRuleContext(ProjectGrammarParser.UnopContext,0)


        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.ExprContext,i)


        def ID(self):
            return self.getToken(ProjectGrammarParser.ID, 0)

        def args(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ArgsContext,0)


        def NUMBER(self):
            return self.getToken(ProjectGrammarParser.NUMBER, 0)

        def STRINGLIT(self):
            return self.getToken(ProjectGrammarParser.STRINGLIT, 0)

        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_expr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpr" ):
                listener.enterExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpr" ):
                listener.exitExpr(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = ProjectGrammarParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 16
        self.enterRecursionRule(localctx, 16, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 133
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,6,self._ctx)
            if la_ == 1:
                self.state = 116
                self.unop()
                self.state = 117
                self.expr(14)
                pass

            elif la_ == 2:
                self.state = 119
                self.match(ProjectGrammarParser.T__0)
                self.state = 120
                self.expr(0)
                self.state = 121
                self.match(ProjectGrammarParser.T__1)
                pass

            elif la_ == 3:
                self.state = 123
                self.match(ProjectGrammarParser.ID)
                self.state = 124
                self.match(ProjectGrammarParser.T__0)
                self.state = 125
                self.args()
                self.state = 126
                self.match(ProjectGrammarParser.T__1)
                pass

            elif la_ == 4:
                self.state = 128
                self.match(ProjectGrammarParser.NUMBER)
                pass

            elif la_ == 5:
                self.state = 129
                self.match(ProjectGrammarParser.ID)
                pass

            elif la_ == 6:
                self.state = 130
                self.match(ProjectGrammarParser.T__26)
                pass

            elif la_ == 7:
                self.state = 131
                self.match(ProjectGrammarParser.T__27)
                pass

            elif la_ == 8:
                self.state = 132
                self.match(ProjectGrammarParser.STRINGLIT)
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 155
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,8,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 153
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
                    if la_ == 1:
                        localctx = ProjectGrammarParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 135
                        if not self.precpred(self._ctx, 13):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 13)")
                        self.state = 136
                        localctx.binop = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 114688) != 0)):
                            localctx.binop = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 137
                        self.expr(14)
                        pass

                    elif la_ == 2:
                        localctx = ProjectGrammarParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 138
                        if not self.precpred(self._ctx, 12):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 12)")
                        self.state = 139
                        localctx.binop = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==17 or _la==18):
                            localctx.binop = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 140
                        self.expr(13)
                        pass

                    elif la_ == 3:
                        localctx = ProjectGrammarParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 141
                        if not self.precpred(self._ctx, 11):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 11)")
                        self.state = 142
                        localctx.binop = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 7864320) != 0)):
                            localctx.binop = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 143
                        self.expr(12)
                        pass

                    elif la_ == 4:
                        localctx = ProjectGrammarParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 144
                        if not self.precpred(self._ctx, 10):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 10)")
                        self.state = 145
                        localctx.binop = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==23 or _la==24):
                            localctx.binop = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 146
                        self.expr(11)
                        pass

                    elif la_ == 5:
                        localctx = ProjectGrammarParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 147
                        if not self.precpred(self._ctx, 9):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 9)")
                        self.state = 148
                        self.match(ProjectGrammarParser.T__24)
                        self.state = 149
                        self.expr(10)
                        pass

                    elif la_ == 6:
                        localctx = ProjectGrammarParser.ExprContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 150
                        if not self.precpred(self._ctx, 8):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 8)")
                        self.state = 151
                        self.match(ProjectGrammarParser.T__25)
                        self.state = 152
                        self.expr(9)
                        pass

             
                self.state = 157
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,8,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ArgsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.ExprContext,i)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_args

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArgs" ):
                listener.enterArgs(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArgs" ):
                listener.exitArgs(self)




    def args(self):

        localctx = ProjectGrammarParser.ArgsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_args)
        self._la = 0 # Token type
        try:
            self.state = 167
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1, 18, 27, 28, 29, 36, 37, 41]:
                self.enterOuterAlt(localctx, 1)
                self.state = 158
                self.expr(0)
                self.state = 163
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==3:
                    self.state = 159
                    self.match(ProjectGrammarParser.T__2)
                    self.state = 160
                    self.expr(0)
                    self.state = 165
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            elif token in [2]:
                self.enterOuterAlt(localctx, 2)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class UnopContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_unop

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterUnop" ):
                listener.enterUnop(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitUnop" ):
                listener.exitUnop(self)




    def unop(self):

        localctx = ProjectGrammarParser.UnopContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_unop)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 169
            _la = self._input.LA(1)
            if not(_la==18 or _la==29):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VarListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def var(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ProjectGrammarParser.VarContext)
            else:
                return self.getTypedRuleContext(ProjectGrammarParser.VarContext,i)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_varList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVarList" ):
                listener.enterVarList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVarList" ):
                listener.exitVarList(self)




    def varList(self):

        localctx = ProjectGrammarParser.VarListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_varList)
        self._la = 0 # Token type
        try:
            self.state = 180
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [36]:
                self.enterOuterAlt(localctx, 1)
                self.state = 171
                self.var()
                self.state = 176
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==3:
                    self.state = 172
                    self.match(ProjectGrammarParser.T__2)
                    self.state = 173
                    self.var()
                    self.state = 178
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 2)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VarContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(ProjectGrammarParser.ID, 0)

        def expr(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ExprContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_var

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVar" ):
                listener.enterVar(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVar" ):
                listener.exitVar(self)




    def var(self):

        localctx = ProjectGrammarParser.VarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_var)
        try:
            self.state = 186
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,13,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 182
                self.match(ProjectGrammarParser.ID)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 183
                self.match(ProjectGrammarParser.ID)
                self.state = 184
                self.match(ProjectGrammarParser.T__6)
                self.state = 185
                self.expr(0)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LoopStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ExprContext,0)


        def stmt(self):
            return self.getTypedRuleContext(ProjectGrammarParser.StmtContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_loopStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLoopStmt" ):
                listener.enterLoopStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLoopStmt" ):
                listener.exitLoopStmt(self)




    def loopStmt(self):

        localctx = ProjectGrammarParser.LoopStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_loopStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 188
            self.match(ProjectGrammarParser.T__29)
            self.state = 189
            self.match(ProjectGrammarParser.T__0)
            self.state = 190
            self.expr(0)
            self.state = 191
            self.match(ProjectGrammarParser.T__1)
            self.state = 192
            self.stmt()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InitStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def dataType(self):
            return self.getTypedRuleContext(ProjectGrammarParser.DataTypeContext,0)


        def ID(self):
            return self.getToken(ProjectGrammarParser.ID, 0)

        def expr(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ExprContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_initStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInitStmt" ):
                listener.enterInitStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInitStmt" ):
                listener.exitInitStmt(self)




    def initStmt(self):

        localctx = ProjectGrammarParser.InitStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_initStmt)
        try:
            self.state = 203
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [31, 32, 33, 34]:
                self.enterOuterAlt(localctx, 1)
                self.state = 194
                self.dataType()
                self.state = 195
                self.match(ProjectGrammarParser.ID)
                self.state = 196
                self.match(ProjectGrammarParser.T__6)
                self.state = 197
                self.expr(0)
                pass
            elif token in [36]:
                self.enterOuterAlt(localctx, 2)
                self.state = 199
                self.match(ProjectGrammarParser.ID)
                self.state = 200
                self.match(ProjectGrammarParser.T__6)
                self.state = 201
                self.expr(0)
                pass
            elif token in [-1]:
                self.enterOuterAlt(localctx, 3)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PostStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(ProjectGrammarParser.ID, 0)

        def expr(self):
            return self.getTypedRuleContext(ProjectGrammarParser.ExprContext,0)


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_postStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPostStmt" ):
                listener.enterPostStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPostStmt" ):
                listener.exitPostStmt(self)




    def postStmt(self):

        localctx = ProjectGrammarParser.PostStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_postStmt)
        try:
            self.state = 213
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,15,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 205
                self.match(ProjectGrammarParser.ID)
                self.state = 206
                self.match(ProjectGrammarParser.T__6)
                self.state = 207
                self.expr(0)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 208
                self.match(ProjectGrammarParser.ID)
                self.state = 209
                self.match(ProjectGrammarParser.T__7)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 210
                self.match(ProjectGrammarParser.ID)
                self.state = 211
                self.match(ProjectGrammarParser.T__8)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)

                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DataTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return ProjectGrammarParser.RULE_dataType

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDataType" ):
                listener.enterDataType(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDataType" ):
                listener.exitDataType(self)




    def dataType(self):

        localctx = ProjectGrammarParser.DataTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_dataType)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 215
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 32212254720) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[8] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 13)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 12)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 11)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 10)
         

            if predIndex == 4:
                return self.precpred(self._ctx, 9)
         

            if predIndex == 5:
                return self.precpred(self._ctx, 8)
         




