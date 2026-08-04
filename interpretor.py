import ast
import operator
import pyttsx3



class CyanoxRuntimeError(Exception):
    pass


class CyanoxInterpreter:
    def __init__(self):
        self.variables = {}
        self.functions = {}
        self.engine = pyttsx3.init()

    def parse(self, code):
        code = code.strip()
        if not code or code.startswith("#"):
            return None

        if code.startswith("let "):
            name, expr, var_type = self._parse_assignment(code[4:])
            return ("let", name, expr, var_type)

        if code.startswith("def "):
            func_name, params, expr = self._parse_function(code[4:])
            return ("def", func_name, params, expr)

        if code.startswith("if ") or code.startswith("elif "):
            return self._parse_conditional(code)

        if code.startswith("else"):
            return self._parse_else(code)

        if code.startswith("loop"):
            return self._parse_loop(code)

        if code.startswith("break"):
            return ("break", "the loop")

        if code.startswith("write(") and code.endswith(")"):
            expr = code[6:-1].strip()
            return ("write", expr)

        if code.startswith("input(") and code.endswith(")"):
            expr = code[6:-1].strip()
            return ("input", expr)

        if code.startswith("speak(") and code.endswith(")"):
            expr = code[len("speak("):-1].strip()
            return ("speak", expr)

    def _parse_assignment(self, text):
        var_type = None
        if text.startswith("int "):
            var_type = "int"
            text = text[4:].lstrip()

        if "=" not in text:
            raise CyanoxRuntimeError("Invalid assignment syntax")
        name, expr = text.split("=", 1)
        name = name.strip()
        if not name.isidentifier():
            raise CyanoxRuntimeError(f"Invalid variable name: {name}")
        return name, expr.strip(), var_type

    def _parse_function(self, text):
        if "=" not in text:
            raise CyanoxRuntimeError("Invalid function syntax")
        header, expr = text.split("=", 1)
        header = header.strip()
        expr = expr.strip()
        if "(" not in header or not header.endswith(")"):
            raise CyanoxRuntimeError("Invalid function header")
        name, params = header.split("(", 1)
        name = name.strip()
        params = params[:-1].strip()
        if not name.isidentifier():
            raise CyanoxRuntimeError(f"Invalid function name: {name}")
        param_list = [p.strip() for p in params.split(",") if p.strip()] if params else []
        for p in param_list:
            if not p.isidentifier():
                raise CyanoxRuntimeError(f"Invalid parameter name: {p}")
        return name, param_list, expr

    def _parse_conditional(self, code):
        keyword, rest = code.split(" ", 1)
        separator = None
        if " then " in rest:
            separator = "then"
        elif ":" in rest:
            separator = ":"
        elif rest.startswith("then "):
            separator = "then"
        else:
            raise CyanoxRuntimeError(f"Invalid {keyword} syntax")

        if separator == "then":
            condition, action = rest.split("then", 1)
        else:
            condition, action = rest.split(":", 1)

        condition = condition.strip()
        action = action.strip()
        if action.startswith("then "):
            action = action[5:].strip()

        invert = False
        if condition.startswith("not "):
            invert = True
            condition = condition[4:].strip()

        if not condition:
            raise CyanoxRuntimeError(f"Invalid {keyword} condition")

        return (keyword, condition, action, invert)

    def _parse_else(self, code):
        action = code[4:].strip()
        if action.startswith(":"):
            action = action[1:].strip()
        if action.startswith("then "):
            action = action[5:].strip()
        if not action:
            raise CyanoxRuntimeError("Invalid else syntax")
        return ("else", action)

    def _parse_loop(self, code):
        action = code[4:].strip()
        if action.startswith(":"):
            action = action[1:].strip()
        if not action:
            return ("loop", "")
        return ("loop", action)

    def execute(self, program_lines):
        index = 0
        while index < len(program_lines):
            raw_line = program_lines[index]
            line = raw_line.strip()
            if not line or line.startswith("#"):
                index += 1
                continue

            if line.startswith("if ") or line.startswith("elif ") or line.startswith("else"):
                group_lines = []
                while index < len(program_lines):
                    next_line = program_lines[index].strip()
                    if not next_line or next_line.startswith("#"):
                        break
                    if not group_lines and next_line.startswith("if "):
                        group_lines.append(next_line)
                    elif group_lines and (next_line.startswith("elif ") or next_line.startswith("else")):
                        group_lines.append(next_line)
                    else:
                        break
                    index += 1
                ret = self._execute_if_group(group_lines)
                if ret == "break":
                    return ret
                continue
            statement = self.parse(line)
            if statement is None:
                index += 1
                continue
            op = statement[0]
            if op == "loop":
                group_lines = []
                while index < len(program_lines):
                    next_line = program_lines[index].strip()
                    if next_line.startswith("end"):
                        break
                    index += 1
                    group_lines.append(next_line)
                self._execute_loop_group(group_lines)
                continue
            if op == "break":
                return "break"
            if op == "let":
                _, name, expr, var_type = statement
                value = self.eval_expr(expr)
                if var_type == "int":
                    try:
                        value = int(value)
                    except (ValueError, TypeError) as exc:
                        raise CyanoxRuntimeError(f"Cannot convert {value!r} to int") from exc
                self.variables[name] = value
            elif op == "def":
                _, name, params, expr = statement
                self.functions[name] = (params, expr)
            elif op == "write":
                _, expr = statement
                value = self.eval_expr(expr)
                if isinstance(value, (list, tuple)):
                    print(" ".join(str(v) for v in value))
                else:
                    print(value)
            elif op == "input":
                _, expr = statement
                prompt = self.eval_expr(expr) if expr else ""
                if prompt is None:
                    prompt = ""
                print_end = False
                try:
                    input(str(prompt))
                except EOFError:
                    pass
            elif op == "speak":
                _, expr = statement
                value = self.eval_expr(expr)
                if isinstance(value, str):
                    self.engine.say(value)
                    self.engine.runAndWait()
                else:
                    raise CyanoxRuntimeError("speak() expects a string only")
            else:
                raise CyanoxRuntimeError(f"Unknown statement type: {op}")
            index += 1

    def _execute_if_group(self, group_lines):
        for line in group_lines:
            statement = self.parse(line)
            if statement is None:
                continue
            op = statement[0]
            if op in ("if", "elif"):
                _, condition, action, invert = statement
                result = bool(self.eval_expr(condition))
                if invert:
                    result = not result
                if result:
                    return self.execute([action])
            elif op == "else":
                _, action = statement
                return self.execute([action])

    def _execute_loop_group(self, group_lines):
        group_lines[0] = self.parse(group_lines[0])[1]
        while True:
            if len(group_lines) < 1:
                return
            ret = self.execute(group_lines)
            if ret == "break":
                return

    def eval_expr(self, expr_text, local_vars=None):
        try:
            tree = ast.parse(expr_text, mode="eval")
        except SyntaxError as exc:
            raise CyanoxRuntimeError(f"Syntax error in expression: {expr_text}") from exc
        return self._eval_ast(tree.body, local_vars or {})

    def _eval_ast(self, node, local_vars):
        if isinstance(node, ast.Constant):
            return node.value

        if isinstance(node, ast.Name):
            if node.id in local_vars:
                return local_vars[node.id]
            if node.id in self.variables:
                return self.variables[node.id]
            raise CyanoxRuntimeError(f"Undefined variable: {node.id}")

        if isinstance(node, ast.BinOp):
            left = self._eval_ast(node.left, local_vars)
            right = self._eval_ast(node.right, local_vars)
            op = self._get_operator(node.op)
            return op(left, right)

        if isinstance(node, ast.UnaryOp):
            operand = self._eval_ast(node.operand, local_vars)
            op = self._get_unary_operator(node.op)
            return op(operand)

        if isinstance(node, ast.BoolOp):
            values = [self._eval_ast(value, local_vars) for value in node.values]
            if isinstance(node.op, ast.And):
                return all(values)
            if isinstance(node.op, ast.Or):
                return any(values)
            raise CyanoxRuntimeError(f"Unsupported boolean operator: {type(node.op).__name__}")

        if isinstance(node, ast.Tuple):
            return tuple(self._eval_ast(elt, local_vars) for elt in node.elts)

        if isinstance(node, ast.List):
            return [self._eval_ast(elt, local_vars) for elt in node.elts]

        if isinstance(node, ast.Compare):
            left = self._eval_ast(node.left, local_vars)
            for op_node, comparator in zip(node.ops, node.comparators):
                right = self._eval_ast(comparator, local_vars)
                op = self._get_comparison_operator(op_node)
                if not op(left, right):
                    return False
                left = right
            return True

        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                func_name = node.func.id
                if func_name == "write":
                    raise CyanoxRuntimeError("write() is a statement, not an expression")
                if func_name == "input":
                    if len(node.args) > 1:
                        raise CyanoxRuntimeError("input() takes at most one argument")
                    prompt = self._eval_ast(node.args[0], local_vars) if node.args else ""
                    return input(str(prompt))
                if func_name not in self.functions:
                    raise CyanoxRuntimeError(f"Undefined function: {func_name}")
                params, expr_text = self.functions[func_name]
                if len(node.args) != len(params):
                    raise CyanoxRuntimeError(f"Expected {len(params)} arguments for {func_name}, got {len(node.args)}")
                arg_values = [self._eval_ast(arg, local_vars) for arg in node.args]
                call_locals = dict(zip(params, arg_values))
                return self.eval_expr(expr_text, call_locals)
            raise CyanoxRuntimeError("Unsupported function call")

        if isinstance(node, ast.Expr):
            return self._eval_ast(node.value, local_vars)

        raise CyanoxRuntimeError(f"Unsupported syntax: {ast.dump(node)}")

    def _get_operator(self, op_node):
        operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.FloorDiv: operator.floordiv,
            ast.Mod: operator.mod,
            ast.Pow: operator.pow,
        }
        op_type = type(op_node)
        if op_type not in operators:
            raise CyanoxRuntimeError(f"Unsupported operator: {op_type.__name__}")
        return operators[op_type]

    def _get_unary_operator(self, op_node):
        operators = {
            ast.UAdd: operator.pos,
            ast.USub: operator.neg,
            ast.Not: operator.not_,
        }
        op_type = type(op_node)
        if op_type not in operators:
            raise CyanoxRuntimeError(f"Unsupported unary operator: {op_type.__name__}")
        return operators[op_type]

    def _get_comparison_operator(self, op_node):
        operators = {
            ast.Eq: operator.eq,
            ast.NotEq: operator.ne,
            ast.Lt: operator.lt,
            ast.LtE: operator.le,
            ast.Gt: operator.gt,
            ast.GtE: operator.ge,
        }
        op_type = type(op_node)
        if op_type not in operators:
            raise CyanoxRuntimeError(f"Unsupported comparison operator: {op_type.__name__}")
        return operators[op_type]


def main():
    import sys

    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        filename = input("Enter Cyanox file: ").strip()

    if not filename:
        print("No file provided")
        return

    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(f"File not found: {filename}")
        return

    interpreter = CyanoxInterpreter()
    try:
        interpreter.execute(lines)
    except CyanoxRuntimeError as exc:
        print(f"Runtime Error: {exc}")


if __name__ == "__main__":
    main()

