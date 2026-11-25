from pathlib import Path

# custom exception
class ConfigurationError(Exception):
    pass

def load_database_port(filename: Path) -> int:
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            return int(content)
    except FileNotFoundError as e:
        raise ConfigurationError(f"Configuration file '{filename}' is missing!") from None
    except ValueError as e:
        raise ConfigurationError(f"Configuration file contains invalid non-numerical port data.") from e

if __name__ == '__main__':
    # get the perent directy where this script is saved
    current_dir = Path(__file__).parent
    missing_file = current_dir / 'non_existent_config.txt'

    print("--- Test 1: Missing File ---")
    
    try:
        load_database_port(missing_file)
    except ConfigurationError as err:
        print(f'Caught: {err}')
        print(f'Original Cause: {err.__cause__}')

    print("\n--- Test 2: Invalid Data Format ---")

    bad_file = current_dir / "bad_config.txt"
    with open(bad_file, 'w', encoding='utf-8') as f :
        f.write("not an integer"); 
        
    try:
        load_database_port(bad_file)
    except ConfigurationError as err:
        print(f'Caught: {err}')
        print(f'Original Cause: {err.__cause__}')
        print(f'Original Cause: {type(err.__cause__)}')
