from pathlib import Path

RED = "\033[31m"
GREEN = "\033[32m"
RESET = "\033[0m"

print(f'{GREEN}{Path(__file__).parents}{RESET}')
print(f'{GREEN}{Path(__file__)}{RESET}')
print(f'{GREEN}{__file__}{RESET}')

