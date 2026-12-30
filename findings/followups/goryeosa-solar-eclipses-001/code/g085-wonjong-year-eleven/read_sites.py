"""Read the original observer conventions as data, without executing upstream programs."""
import ast
from pathlib import Path
def constant(filename,key):
    def value(n):
        if isinstance(n,ast.BinOp):
            left,right=value(n.left),value(n.right)
            if isinstance(n.op,ast.Add):return left+right
            if isinstance(n.op,ast.Div):return left/right
            raise ValueError(type(n.op))
        return ast.literal_eval(n)
    for stmt in ast.parse(Path(filename).read_text()).body:
        if isinstance(stmt,ast.Assign) and any(isinstance(t,ast.Name) and t.id==key for t in stmt.targets):
            return value(stmt.value)
    raise KeyError(key)
