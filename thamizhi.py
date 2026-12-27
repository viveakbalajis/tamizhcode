#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""தமிழி 0.1 - Tamil-first programming language prototype."""
import ast
import re
import sys


class ThamizhiError(Exception):
    pass


def remove_comment(line):
    quote = None
    escaped = False
    for i, ch in enumerate(line):
        if escaped:
            escaped = False
        elif ch == "\\":
            escaped = True
        elif quote:
            if ch == quote:
                quote = None
        elif ch in ("'", '"'):
            quote = ch
        elif ch == "#":
            return line[:i]
    return line


def evaluate(text, variables):
    text = re.sub(r"\bஉண்மை\b", "True", text.strip())
    text = re.sub(r"\bபொய்\b", "False", text)
    text = re.sub(r"\bவெற்று\b", "None", text)
    try:
        root = ast.parse(text, mode="eval").body
    except SyntaxError as exc:
        raise ThamizhiError(f"தவறான வெளிப்பாடு: {text}") from exc

    def ev(n):
        if isinstance(n, ast.Constant):
            return n.value
        if isinstance(n, ast.Name):
            if n.id not in variables:
                raise ThamizhiError(f"'{n.id}' என்ற மாறி வரையறுக்கப்படவில்லை.")
            return variables[n.id]
        if isinstance(n, ast.BinOp):
            a, b = ev(n.left), ev(n.right)
            operations = {
                ast.Add: lambda: a + b, ast.Sub: lambda: a - b,
                ast.Mult: lambda: a * b, ast.Div: lambda: a / b,
                ast.FloorDiv: lambda: a // b, ast.Mod: lambda: a % b,
                ast.Pow: lambda: a ** b,
            }
            if type(n.op) not in operations:
                raise ThamizhiError("ஆதரிக்கப்படாத கணிதச் செயல்.")
            return operations[type(n.op)]()
        if isinstance(n, ast.UnaryOp):
            v = ev(n.operand)
            if isinstance(n.op, ast.USub): return -v
            if isinstance(n.op, ast.UAdd): return +v
            if isinstance(n.op, ast.Not): return not v
        if isinstance(n, ast.BoolOp):
            if isinstance(n.op, ast.And): return all(ev(x) for x in n.values)
            if isinstance(n.op, ast.Or): return any(ev(x) for x in n.values)
        if isinstance(n, ast.Compare):
            left = ev(n.left)
            for op, item in zip(n.ops, n.comparators):
                right = ev(item)
                funcs = {
                    ast.Eq: lambda: left == right, ast.NotEq: lambda: left != right,
                    ast.Lt: lambda: left < right, ast.LtE: lambda: left <= right,
                    ast.Gt: lambda: left > right, ast.GtE: lambda: left >= right,
                }
                if type(op) not in funcs:
                    raise ThamizhiError("ஆதரிக்கப்படாத ஒப்பீடு.")
                if not funcs[type(op)](): return False
                left = right
            return True
        raise ThamizhiError(f"ஆதரிக்கப்படாத வெளிப்பாடு: {type(n).__name__}")
    return ev(root)


class Interpreter:
    def __init__(self, input_fn=input, output_fn=print, max_steps=100000):
        self.variables = {}
        self.input = input_fn
        self.output = output_fn
        self.max_steps = max_steps
        self.steps = 0

    def parse_block(self, lines, pos=0, stop_words=()):
        statements = []
        while pos < len(lines):
            line_no, line = lines[pos]
            if line in stop_words:
                return statements, pos, line

            if line.endswith("என்றால்"):
                condition = self.get_condition(line, "என்றால்", line_no)
                yes, pos, marker = self.parse_block(lines, pos + 1, ("இல்லையெனில்", "முடி"))
                no = []
                if marker == "இல்லையெனில்":
                    no, pos, marker = self.parse_block(lines, pos + 1, ("முடி",))
                if marker != "முடி":
                    raise ThamizhiError(f"வரி {line_no}: 'முடி' எதிர்பார்க்கப்பட்டது.")
                statements.append(("if", condition, yes, no, line_no))
                pos += 1
                continue

            if line.endswith("என்றிருக்கும் வரை"):
                condition = self.get_condition(line, "என்றிருக்கும் வரை", line_no)
                body, pos, marker = self.parse_block(lines, pos + 1, ("முடி",))
                if marker != "முடி":
                    raise ThamizhiError(f"வரி {line_no}: 'முடி' எதிர்பார்க்கப்பட்டது.")
                statements.append(("while", condition, body, line_no))
                pos += 1
                continue

            if line in ("முடி", "இல்லையெனில்"):
                raise ThamizhiError(f"வரி {line_no}: எதிர்பாராத '{line}'.")
            statements.append(("line", line, line_no))
            pos += 1
        return statements, pos, None

    @staticmethod
    def get_condition(line, suffix, line_no):
        condition = line[:-len(suffix)].strip()
        if len(condition) < 2 or not (condition.startswith("(") and condition.endswith(")")):
            raise ThamizhiError(f"வரி {line_no}: நிபந்தனையை ( ) குறிக்குள் எழுதவும்.")
        return condition[1:-1].strip()

    def run(self, source):
        lines = []
        for number, raw in enumerate(source.splitlines(), 1):
            line = remove_comment(raw).strip()
            if line:
                lines.append((number, line))
        program, pos, marker = self.parse_block(lines)
        if marker:
            raise ThamizhiError(f"எதிர்பாராத block முடிவு: {marker}")
        self.execute(program)
        return self.variables

    def execute(self, statements):
        for statement in statements:
            self.steps += 1
            if self.steps > self.max_steps:
                raise ThamizhiError("செயல்பாட்டு வரம்பு மீறப்பட்டது. முடிவில்லா சுழற்சி இருக்கலாம்.")
            kind = statement[0]
            if kind == "if":
                _, condition, yes, no, line_no = statement
                self.execute(yes if evaluate(condition, self.variables) else no)
            elif kind == "while":
                _, condition, body, line_no = statement
                while evaluate(condition, self.variables):
                    self.execute(body)
            else:
                _, line, line_no = statement
                self.execute_line(line, line_no)

    def execute_line(self, line, line_no):
        line = line.rstrip(".").strip()

        # "கேள்வி" என்று கேட்டு பெயரில் பெறு.
        m = re.fullmatch(r'(.+?)\s+என்று\s+கேட்டு\s+(.+?)-இல்\s+பெறு', line)
        if m:
            prompt = evaluate(m.group(1), self.variables)
            self.variables[m.group(2).strip()] = self.input(str(prompt))
            return

        # expression என்று சொல்.
        m = re.fullmatch(r'(.+?)\s+என்று\s+சொல்', line)
        if m:
            self.output(evaluate(m.group(1), self.variables))
            return

        # expression-ஐ அச்சிடு.
        m = re.fullmatch(r'(.+?)-ஐ\s+அச்சிடு', line)
        if m:
            self.output(evaluate(m.group(1), self.variables))
            return

        # name = expression (str.isidentifier supports Tamil combining marks)
        if "=" in line:
            name, expression = line.split("=", 1)
            name = name.strip()
            expression = expression.strip()
            if name.isidentifier() and expression:
                self.variables[name] = evaluate(expression, self.variables)
                return

        raise ThamizhiError(f"வரி {line_no}: புரியாத கட்டளை: {line}")


def main():
    if len(sys.argv) != 2:
        print("பயன்பாடு: python thamizhi.py <கோப்பு.tmi>")
        raise SystemExit(2)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            Interpreter().run(f.read())
    except (OSError, ThamizhiError, ZeroDivisionError, TypeError, ValueError) as exc:
        print(f"தமிழி பிழை: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
