"""How Python runs your code.

Your code -> tokens -> syntax tree -> bytecode -> output

Python does all of this every time you run a file.
Here we do each step by hand, so we can see it.
"""

import ast
import dis
import io
import tokenize

source = "total = 100 + 18\nprint(total)\n"


print("STEP 1: TOKENS")
# Python cuts the text into small pieces: names, numbers and symbols.
for token in tokenize.generate_tokens(io.StringIO(source).readline):
    if token.string.strip():  # skip line breaks and the end marker
        print(f"  {tokenize.tok_name[token.type]:<7} {token.string}")


print("\nSTEP 2: SYNTAX TREE")
# The tokens become a tree that shows what belongs to what.
tree = ast.parse(source)
print(ast.dump(tree, indent=2))


print("\nSTEP 3: BYTECODE")
# The tree is compiled into small, simple instructions.
# Look for 118: Python already did 100 + 18 while compiling.
# The instruction names can change between Python versions.
bytecode = compile(tree, filename="bill.py", mode="exec")
for step in dis.get_instructions(bytecode):
    value = step.argrepr or step.argval or ""
    print(f"  {step.opname:<16} {value}".rstrip())


print("\nSTEP 4: OUTPUT")
# The interpreter runs the instructions one by one.
exec(bytecode)  # 118
