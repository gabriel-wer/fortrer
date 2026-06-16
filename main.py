from dataclasses import dataclass
from enum import Enum, auto

class TokenType(Enum):
    NUMBER = auto()
    PLUS = auto()
    MINUS = auto()
    PRINT = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    DUP = auto()
    DROP = auto()
    OVER = auto()
    SWAP = auto()
    NONE = auto()

@dataclass(frozen=True)
class Token:
    Type: TokenType
    Value: int | None

class Stack:
    def __init__(self):
        self.values: list[int] = []

    def pop(self) -> int:
        return self.values.pop()

    def append(self, value: int):
        self.values.append(value)

    def print(self):
        print(self.pop())

    def get(self, pos):
        return self.values[pos]

def lexer(code: str) -> Token:
    match code.lower():
        case str() if code.isnumeric():
            return Token(Type = TokenType.NUMBER, Value = int(code))
        case "+":
            return Token(Type = TokenType.PLUS, Value = None)
        case "-":
            return Token(Type = TokenType.MINUS, Value = None)
        case ".":
            return Token(Type = TokenType.PRINT, Value = None)
        case "*":
            return Token(Type = TokenType.MULTIPLY, Value = None)
        case "/":
            return Token(Type = TokenType.DIVIDE, Value = None)
        case "dup":
            return Token(Type = TokenType.DUP, Value = None)
        case "drop":
            return Token(Type = TokenType.DROP, Value = None)
        case "over":
            return Token(Type = TokenType.OVER, Value = None)
        case "swap":
            return Token(Type = TokenType.SWAP, Value = None)
        case _:
            return Token(Type = TokenType.NONE, Value = None)

def evaluate(stack: Stack, token: Token):
    match token.Type:
        case TokenType.NUMBER:
            if token.Value != None:
                stack.append(token.Value)
        case TokenType.PLUS: 
            v1 = stack.pop()
            v2 = stack.pop()
            stack.append(v1 + v2)
        case TokenType.MINUS:
            v1 = stack.pop()
            v2 = stack.pop()
            stack.append(v2 - v1)
        case TokenType.MULTIPLY:
            v1 = stack.pop()
            v2 = stack.pop()
            stack.append(v2 * v1)
        case TokenType.DIVIDE:
            v1 = stack.pop()
            v2 = stack.pop()
            stack.append(v2 // v1)
        case TokenType.PRINT:
            stack.print()
        case TokenType.DUP:
            stack.append(stack.get(-1))
        case TokenType.DROP:
            stack.pop()
        case TokenType.OVER:
            stack.append(stack.get(-2))
        case TokenType.SWAP:
            v1 = stack.pop()
            v2 = stack.pop()
            stack.append(v1)
            stack.append(v2)
        case TokenType.NONE:
            pass

stack = Stack()

while True:
    line = input("> ")
    for c in line.split(" "):
        token = lexer(c)
        evaluate(stack, token)
