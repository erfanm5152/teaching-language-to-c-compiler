# Generated from ProjectGrammar.g4 by ANTLR 4.13.1
from antlr4 import *
import re

# TODO نیاز هست که اطلاعات هر تابع را به صورت یک دیکشنری نگه داری کنیم تا با استفاده از آن در هنگام فراخوانی تابع بتونیم پارامتر های لازم را در سیمبل تیبل قرار بدیم.
# TODO یک کاری هم که میشه کرد اینکه توی اون دیکشنری کد هر تابع را نگه داریم تا هر جا که نیاز بود اضافش کنیم، نه هنگام تعریف تابع.
if "." in __name__:
    from .ProjectGrammarParser import ProjectGrammarParser
else:
    from ProjectGrammarParser import ProjectGrammarParser

BOUND = {'name': 'boundary', 'type': 'boundary'}


# This class defines a complete listener for a parse tree produced by ProjectGrammarParser.
class ProjectGrammarListener(ParseTreeListener):

    def __init__(self):
        self.code = []
        self.temp_counter = 0
        self.label_counter = 0
        self.functions_details = {}
        self.current_function = []
        self.end_func_label = ''
        self.keywords = {"if", "else", "while", "for", "return", "decide"}
        self.symbol_table = []
        self.top = 0
        self.number = 0

    def get_temp(self):
        temp = f"t{self.temp_counter}"
        self.temp_counter += 1
        return temp

    def get_label(self):
        label = f"LABEL_{self.label_counter}"
        self.label_counter += 1
        return label

    def pop_scope(self):
        count = 0
        for i in range(len(self.symbol_table) - 1, -1, -1):
            if self.symbol_table[i] == BOUND:
                self.symbol_table = self.symbol_table[:i]
                break
            count += 1
        self.top -= count
        return count

    def get_index_from_table(self, name):
        index = None
        count = 1
        for i in range(len(self.symbol_table) - 1, -1, -1):
            if self.symbol_table[i]['name'] == name:
                index = i
                break
            if self.symbol_table[i] != BOUND:
                count += 1

        return -count, index

    def format_code(self, code):
        # اضافه کردن عدد به لیبل‌ها
        pattern_label = re.compile(r'(\b\w+)(:)')
        modified_string = pattern_label.sub(r'\g<1>' + str(self.number) + r'\2', code)
        # اضافه کردن عدد به لیبل‌های بعد از goto
        pattern_goto = re.compile(r'(goto\s+\b\w+)')
        modified_string = pattern_goto.sub(r'\g<1>' + str(self.number), modified_string)
        self.number += 1
        return modified_string

    # Enter a parse tree produced by ProjectGrammarParser#program.
    def enterProgram(self, ctx: ProjectGrammarParser.ProgramContext):
        self.symbol_table.append(BOUND)

    # Exit a parse tree produced by ProjectGrammarParser#program.
    def exitProgram(self, ctx: ProjectGrammarParser.ProgramContext):
        ctx.code = []
        ctx.code.append("#include <stdio.h>")
        ctx.code.append('#define printInt(k) printf("%d\\n", k)')
        ctx.code.append('#define printDouble(x) printf("%f\\n", x)')
        ctx.code.append('int readInt() { int x;scanf(" %d", &x);return x; }')
        ctx.code.append('double readDouble() { double x; scanf("%f", &x); return x; }')
        ctx.code.append('#define printString(t) printf("%s\\n", t)')
        ctx.code.append("union cell { int i; double d; void* l; };")
        ctx.code.append("union cell m[1000000];")
        ctx.code.append("union cell return_value;")
        ctx.code.append("int top = 0;")
        ctx.code.append("int bottom = 999999;")
        ctx.code.append("int main(){")
        ctx.code.append("goto main;")
        ctx.code.append(ctx.funcList().code)
        ctx.code.append("return 0; }")
        self.code = ctx.code
        self.pop_scope()

    # Enter a parse tree produced by ProjectGrammarParser#funcList.
    def enterFuncList(self, ctx: ProjectGrammarParser.FuncListContext):
        pass

    # Exit a parse tree produced by ProjectGrammarParser#funcList.
    def exitFuncList(self, ctx: ProjectGrammarParser.FuncListContext):
        ctx.code = "\n".join([func.code for func in ctx.funcDef()])

    # Enter a parse tree produced by ProjectGrammarParser#funcDef.
    def enterFuncDef(self, ctx: ProjectGrammarParser.FuncDefContext):
        self.symbol_table.append(BOUND)
        self.current_function.append(ctx.ID().getText())

    # Exit a parse tree produced by ProjectGrammarParser#funcDef.
    def exitFuncDef(self, ctx: ProjectGrammarParser.FuncDefContext):
        ctx.code = ''
        if ctx.ID().getText() == 'main':
            ctx.code = f"{ctx.ID().getText()}: \n {ctx.codeBlock().code}"
        else:
            ID = ctx.ID().getText()
            self.functions_details[ID] = {}
            self.functions_details[ID]['code'] = f"{ctx.ID().getText()}: \n {ctx.codeBlock().code} \nend_{ID}:\n"
            self.functions_details[ID]['return_type'] = ctx.dataType().getText()
            self.functions_details[ID]['paramList'] = []
            for param in ctx.paramList().param():
                self.functions_details[ID]['paramList'].append(param.code)
        self.current_function = self.current_function[:-1]
        self.pop_scope()

    # Enter a parse tree produced by ProjectGrammarParser#paramList.
    def enterParamList(self, ctx: ProjectGrammarParser.ParamListContext):
        pass

    # Exit a parse tree produced by ProjectGrammarParser#paramList.
    def exitParamList(self, ctx: ProjectGrammarParser.ParamListContext):
        for param in ctx.param():
            self.symbol_table.append(param.code)

    # Enter a parse tree produced by ProjectGrammarParser#param.
    def enterParam(self, ctx: ProjectGrammarParser.ParamContext):
        pass

    # Exit a parse tree produced by ProjectGrammarParser#param.
    def exitParam(self, ctx: ProjectGrammarParser.ParamContext):
        ctx.code = {'name': ctx.ID().getText(), 'type': ctx.dataType().getText()}

    # Enter a parse tree produced by ProjectGrammarParser#codeBlock.
    def enterCodeBlock(self, ctx: ProjectGrammarParser.CodeBlockContext):
        self.symbol_table.append(BOUND)

    # Exit a parse tree produced by ProjectGrammarParser#codeBlock.
    def exitCodeBlock(self, ctx: ProjectGrammarParser.CodeBlockContext):
        ctx.code = ctx.stmtList().code
        ctx.code += f'\ntop-={self.pop_scope()};\n'

    # Enter a parse tree produced by ProjectGrammarParser#stmtList.
    def enterStmtList(self, ctx: ProjectGrammarParser.StmtListContext):
        pass

    # Exit a parse tree produced by ProjectGrammarParser#stmtList.
    def exitStmtList(self, ctx: ProjectGrammarParser.StmtListContext):
        ctx.code = '\n'.join([stmt.code for stmt in ctx.stmt()])

    # Enter a parse tree produced by ProjectGrammarParser#stmt.
    def enterStmt(self, ctx: ProjectGrammarParser.StmtContext):
        pass

    # Exit a parse tree produced by ProjectGrammarParser#stmt.
    def exitStmt(self, ctx: ProjectGrammarParser.StmtContext):
        ctx.code = ''
        if ctx.getChild(0) == ';':
            ctx.code = "\n"
        elif ctx.codeBlock():
            ctx.code = ctx.codeBlock().code
        elif ctx.dataType():
            count = 0
            datatype = ctx.dataType().getText()
            field = ''
            default_value = None
            if datatype == 'int' or datatype == 'boolean':
                field = 'i'
                default_value = 0
            elif datatype == 'double':
                field = 'd'
                default_value = 0.0
            else:
                field = 'l'
                default_value = 'NULL'
            for var in ctx.varList().var():
                ID = var.ID().getText()
                if var.expr():
                    if count != 0:
                        raise SyntaxError('It is not possible to set a parameter other than the first parameter.')
                    if var.expr().args():
                        if var.expr().ID().getText() == 'readInt' or var.expr().ID().getText() == 'readDouble':
                            ctx.code += f"{var.expr().code}\nm[top].{field}= {var.expr().ID().getText()}() ;\n top++;"
                    else:
                        ctx.code += f"{var.expr().code}\nm[top].{field}= m[top{self.get_index_from_table(var.expr().place)[0]:+}].{field};\n top++;\n"
                    self.symbol_table.append({'name': ID, 'type': ctx.dataType().getText()})
                    self.top += 1
                else:
                    ctx.code += f"m[top].{field}={default_value};\n top++;\n"
                    self.symbol_table.append({'name': ID, 'type': ctx.dataType().getText()})
                    self.top += 1
                count += 1
        elif ctx.ID():
            ID = ctx.ID().getText()
            datatype = self.symbol_table[self.get_index_from_table(ID)[1]]['type']
            field = ''
            if datatype == 'int' or datatype == 'boolean':
                field = 'i'
            elif datatype == 'double':
                field = 'd'
            else:
                field = 'l'
            if ctx.expr():
                ctx.code += f'{ctx.expr().code}\nm[top{self.get_index_from_table(ID)[0]:+}].{field} = m[top{self.get_index_from_table(ctx.expr().place)[0]:+}].{field};\n'
            elif ctx.getChild(1).getText() == '++':
                temp1 = self.get_temp()
                self.symbol_table.append({'name': temp1, 'type': datatype})
                ctx.code += f'm[top].i=1;\n top++;\n'
                self.top += 1
                ctx.code += f'm[top{self.get_index_from_table(ID)[0]:+}].{field} = m[top{self.get_index_from_table(ID)[0]:+}].{field} + m[top{self.get_index_from_table(temp1)[0]:+}].i;\n'
            else:  # --
                temp1 = self.get_temp()
                self.symbol_table.append({'name': temp1, 'type': datatype})
                ctx.code += f'm[top].i=1;\n top++;\n'
                self.top += 1
                ctx.code += f'm[top{self.get_index_from_table(ID)[0]:+}].{field} = m[top{self.get_index_from_table(ID)[0]:+}].{field} - m[top{self.get_index_from_table(temp1)[0]:+}].i;\n'
        elif ctx.getChild(0).getText() == 'return':
            if self.current_function[-1] != 'main':
                if ctx.expr():

                    # ctx.code = f"{ctx.expr().code}\n"
                    # ctx.code += f"m[bottom+2].i = m[top+{ctx.expr().place}].i;\n"
                    # ctx.code += "top = m[bottom].i;\n"
                    ctx.code = f'\n{ctx.expr().code}\n'
                    if ctx.expr().type == 'int':
                        f = 'i'
                    elif ctx.expr().type == 'double':
                        f = 'd'
                    else:
                        f = 'l'
                    ctx.code += f'return_value.{f} = m[top{self.get_index_from_table(ctx.expr().place)[0]}].{f};\n goto end_{self.current_function[-1]};\n'
                    print(self.symbol_table)
                else:
                    ctx.code += 'return_value.i = m[top].i;\n'

        elif ctx.getChild(0).getText() == 'while':
            start_label = self.get_label()
            end_label = self.get_label()
            ctx.code += f"top += {str(ctx.expr().code).split('if')[0].count('top++')};\n"
            ctx.code += f"{start_label}:\n"
            ctx.code += f"top -= {str(ctx.expr().code).split('if')[0].count('top++')};\n"
            ctx.code += f"{ctx.expr().code}\n"
            ctx.code += f"if (m[top{self.get_index_from_table(ctx.expr().place)[0]:+}].i == 0) goto {end_label};\n"
            ctx.code += ctx.stmt(0).code
            ctx.code += f"goto {start_label};\n"
            ctx.code += f"{end_label}:\n"
        elif ctx.getChild(0).getText() == 'if':
            else_label = self.get_label()
            end_label = self.get_label()
            ctx.code += f"{ctx.expr().code}\n"
            ctx.code += f"if (m[top{self.get_index_from_table(ctx.expr().place)[0]:+}].i == 0) goto {else_label};\n"
            ctx.code += ctx.stmt(0).code
            ctx.code += f"goto {end_label};\n"
            ctx.code += f"{else_label}:\n"
            if ctx.stmt(1):
                ctx.code += ctx.stmt(1).code
            ctx.code += f"{end_label}:\n"
        elif ctx.expr():
            ctx.code += f'{ctx.expr().code}'

    # Enter a parse tree produced by ProjectGrammarParser#varList.
    def enterVarList(self, ctx: ProjectGrammarParser.VarListContext):
        # TODO bashad ya nabashad? bashe ham faghat baraye yeki az id ha kar mikonad
        # for var in ctx.var():
        #     ID = var.ID().getText()
        #     if var.expr():
        #         self.symbol_table.append({'name': ID, 'type': '-'})
        #         self.top += 1
        pass

    # Exit a parse tree produced by ProjectGrammarParser#varList.
    def exitVarList(self, ctx: ProjectGrammarParser.VarListContext):
        pass

    # Enter a parse tree produced by ProjectGrammarParser#var.
    def enterVar(self, ctx: ProjectGrammarParser.VarContext):
        pass

    # Exit a parse tree produced by ProjectGrammarParser#var.
    def exitVar(self, ctx: ProjectGrammarParser.VarContext):
        pass

    # Enter a parse tree produced by ProjectGrammarParser#expr.
    def enterExpr(self, ctx: ProjectGrammarParser.ExprContext):
        pass

    # Exit a parse tree produced by ProjectGrammarParser#expr.
    def exitExpr(self, ctx: ProjectGrammarParser.ExprContext):
        ctx.code = ''
        if ctx.unop():
            op = ctx.unop().getText()
            temp = self.get_temp()
            if op == '-':
                if ctx.expr(0).type == 'int':
                    ctx.code = f"{ctx.expr(0).code}\nm[top].i = -m[top{self.get_index_from_table(ctx.expr(0).place)[0]:+}].i;\n top++;"
                    ctx.type = 'int'
                elif ctx.expr(0).type == 'double':
                    ctx.code = f"{ctx.expr(0).code}\nm[top].d = -m[top{self.get_index_from_table(ctx.expr(0).place)[0]:+}].d;\n top++;"
                    ctx.type = 'double'
            elif op == '!':
                ctx.code = f"{ctx.expr(0).code}\nm[top].i = !m[top{self.get_index_from_table(ctx.expr(0).place)[0]:+}].i;\n top++;"
                ctx.type = 'int'
            self.symbol_table.append({'name': temp, 'type': 'int'})  # TODO
            self.top += 1
            ctx.place = temp
        elif len(ctx.expr()) == 2:
            left = ctx.expr(0)
            right = ctx.expr(1)
            op = ctx.getChild(1).getText()
            temp = self.get_temp()
            if op in ['*', '/', '%', '+', '-']:
                if left.type == 'int' and right.type == 'int':
                    ctx.code = f"{left.code}\n{right.code}\nm[top].i = m[top{self.get_index_from_table(left.place)[0]:+}].i {op} m[top{self.get_index_from_table(right.place)[0]:+}].i;\n top++;\n"
                    ctx.type = 'int'
                else:
                    if left.type == 'int':
                        ctx.code = f"{left.code}\n{right.code}\nm[top].d = m[top{self.get_index_from_table(left.place)[0]:+}].i {op} m[top{self.get_index_from_table(right.place)[0]:+}].d;\n top++;\n"
                    elif right.type == 'int':
                        ctx.code = f"{left.code}\n{right.code}\nm[top].d = m[top{self.get_index_from_table(left.place)[0]:+}].d {op} m[top{self.get_index_from_table(right.place)[0]:+}].i;\n top++;\n"
                    else:
                        ctx.code = f"{left.code}\n{right.code}\nm[top].d = m[top{self.get_index_from_table(left.place)[0]:+}].d {op} m[top{self.get_index_from_table(right.place)[0]:+}].d;\n top++;\n"
                    ctx.type = 'double'
            elif op in ['<', '<=', '>', '>=', '==', '!=']:
                if left.type == 'int' and right.type == 'int':
                    ctx.code = f"{left.code}\n{right.code}\nm[top].i = m[top{self.get_index_from_table(left.place)[0]:+}].i {op} m[top{self.get_index_from_table(right.place)[0]:+}].i;\n top++;\n"
                else:
                    if left.type == 'int':
                        ctx.code = f"{left.code}\n{right.code}\nm[top].i = m[top{self.get_index_from_table(left.place)[0]:+}].i {op} m[top{self.get_index_from_table(right.place)[0]:+}].d;\n top++;\n"
                    elif right.type == 'int':
                        ctx.code = f"{left.code}\n{right.code}\nm[top].i = m[top{self.get_index_from_table(left.place)[0]:+}].d {op} m[top{self.get_index_from_table(right.place)[0]:+}].i;\n top++;\n"
                    else:
                        ctx.code = f"{left.code}\n{right.code}\nm[top].i = m[top{self.get_index_from_table(left.place)[0]:+}].d {op} m[top{self.get_index_from_table(right.place)[0]:+}].d;\n top++;\n"
                ctx.type = 'int'
            elif op == '&&':

                ctx.code = f"{left.code}\n{right.code}\nm[top].i = m[top{self.get_index_from_table(left.place)[0]:+}].i && m[top{self.get_index_from_table(right.place)[0]:+}].i;\n top++;\n"
                ctx.type = 'int'
            elif op == '||':
                ctx.code = f"{left.code}\n{right.code}\nm[top].i = m[top{self.get_index_from_table(left.place)[0]:+}].i || m[top{self.get_index_from_table(right.place)[0]:+}].i;\n top++;\n"
                ctx.type = 'int'
            self.symbol_table.append({'name': temp, 'type': f'{ctx.type}'})
            self.top += 1
            ctx.place = temp
        elif len(ctx.expr()) == 1:
            ctx.code = ctx.expr(0).code
            ctx.place = ctx.expr(0).place
            ctx.type = ctx.expr(0).type
        elif ctx.args():
            ctx.code = ''
            ID = ctx.ID().getText()
            if ID == 'printInt' or ID == 'printDouble' or ID == 'readInt' or ID == 'readDouble' or ID == 'printString':
                if ID == 'printInt':
                    f = 'i'
                if ID == 'printDouble':
                    f = 'd'
                if ID == 'printString':
                    f = 'l'
                ctx.code = f'{ctx.args().expr(0).code}\n{ID}(m[top{self.get_index_from_table(ctx.args().expr(0).place)[0]:+}].{f});\n'
            else:
                self.symbol_table.append(BOUND)
                ctx.code += ctx.args().code
                function_details = self.functions_details[ID]
                exprs = ctx.args().expr()
                if len(exprs) != len(function_details['paramList']):
                    raise SyntaxError('The number of function parameters is not correct')
                for i in range(len(exprs)):
                    if exprs[i].type != function_details['paramList'][i]['type']:
                        raise SyntaxError(f'The {i} type parameter is not correct.')
                    # ctx.code += f'm[top] = m[top{self.get_index_from_table(exprs[i].place)[0]:+}];\ntop++;\n'
                    # self.symbol_table.append(function_details['paramList'][i])
                    # self.top += 1
                ctx.code += self.format_code(function_details['code'])
                ctx.code += f'\ntop-={self.pop_scope()};\n'



        elif ctx.NUMBER():
            temp = self.get_temp()
            if '.' in ctx.NUMBER().getText() or 'e' in ctx.NUMBER().getText():
                ctx.code = f"m[top].d = {ctx.NUMBER().getText()};\n top++;"
                ctx.type = 'double'
                self.symbol_table.append({'name': temp, 'type': 'double'})
            else:
                ctx.code = f"m[top].i = {ctx.NUMBER().getText()};\n top++;"
                ctx.type = 'int'
                self.symbol_table.append({'name': temp, 'type': 'int'})
            self.top += 1
            ctx.place = temp
        elif ctx.ID():
            temp = self.get_temp()
            offset, index = self.get_index_from_table(ctx.ID().getText())
            if self.symbol_table[index]['type'] == 'int':
                ctx.code = f"m[top].i = m[top{offset:+}].i;\n top++;\n"
                ctx.type = 'int'
            elif self.symbol_table[index]['type'] == 'double':
                ctx.code = f"m[top].d = m[top{offset:+}].d;\n top++;\n"
                ctx.type = 'double'
            else:
                ctx.code = f"m[top].l = m[top{offset:+}].l;\n top++;\n"
                ctx.type = 'str'
            self.symbol_table.append({'name': temp, 'type': '-'})
            self.top += 1
            ctx.place = temp
        elif ctx.STRINGLIT():
            temp = self.get_temp()
            ctx.code = f"m[top].l = {ctx.STRINGLIT().getText()};\n top++;\n"
            ctx.place = temp
            ctx.type = 'str'
            self.symbol_table.append({'name': temp, 'type': 'str'})
            self.top += 1
        else:
            temp = self.get_temp()
            if ctx.getChild(0).getText() == 'true':
                ctx.code = f"m[top].i = 1;\n top++;\n"
            else:
                ctx.code = f"m[top].i = 0;\n top++;\n"
            ctx.place = temp
            ctx.type = 'int'
            self.symbol_table.append({'name': temp, 'type': 'int'})
            self.top += 1
        # print(self.symbol_table)

    # Enter a parse tree produced by ProjectGrammarParser#args.
    def enterArgs(self, ctx: ProjectGrammarParser.ArgsContext):
        pass

    # Exit a parse tree produced by ProjectGrammarParser#args.
    def exitArgs(self, ctx: ProjectGrammarParser.ArgsContext):
        ctx.code = ''
        for expr in ctx.expr():
            ctx.code += f'{expr.code} \n'

    # Enter a parse tree produced by ProjectGrammarParser#unop.
    def enterUnop(self, ctx: ProjectGrammarParser.UnopContext):
        pass

    # Exit a parse tree produced by ProjectGrammarParser#unop.
    def exitUnop(self, ctx: ProjectGrammarParser.UnopContext):
        pass

    # Enter a parse tree produced by ProjectGrammarParser#loopStmt.
    def enterLoopStmt(self, ctx: ProjectGrammarParser.LoopStmtContext):
        pass

    # Exit a parse tree produced by ProjectGrammarParser#loopStmt.
    def exitLoopStmt(self, ctx: ProjectGrammarParser.LoopStmtContext):
        pass

    # Enter a parse tree produced by ProjectGrammarParser#initStmt.
    def enterInitStmt(self, ctx: ProjectGrammarParser.InitStmtContext):
        pass

    # Exit a parse tree produced by ProjectGrammarParser#initStmt.
    def exitInitStmt(self, ctx: ProjectGrammarParser.InitStmtContext):
        pass

    # Enter a parse tree produced by ProjectGrammarParser#postStmt.
    def enterPostStmt(self, ctx: ProjectGrammarParser.PostStmtContext):
        pass

    # Exit a parse tree produced by ProjectGrammarParser#postStmt.
    def exitPostStmt(self, ctx: ProjectGrammarParser.PostStmtContext):
        pass

    # Enter a parse tree produced by ProjectGrammarParser#dataType.
    def enterDataType(self, ctx: ProjectGrammarParser.DataTypeContext):
        pass

    # Exit a parse tree produced by ProjectGrammarParser#dataType.
    def exitDataType(self, ctx: ProjectGrammarParser.DataTypeContext):
        pass

    def enterID(self, ctx):
        if ctx.getText() in self.keywords:
            raise ValueError(f"Invalid identifier: '{ctx.getText()}' is a reserved keyword")


del ProjectGrammarParser
