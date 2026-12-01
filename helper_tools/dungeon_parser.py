"""
Dungeon Parser for AP-Pokeclicker

This tool reads Dungeon.ts and extracts dungeon data in a format suitable
for the Archipelago Pokeclicker integration, specifically generating 
DUNGEON_RULES with minion_attack values.

The minion_attack value comes from the baseHealth parameter of each dungeon.
"""

from pathlib import Path
import re

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent / "AP-Pokeclicker"
DUNGEONS_PATH = PROJECT_DIR / "src" / "scripts" / "dungeons" / "Dungeon.ts"
OUTPUT_PATH = SCRIPT_DIR / "dungeon_output.txt"


def read_source(path):
    """
    Read a TypeScript file and strip comments while preserving strings.
    Similar to the pokemon_parser approach.
    """
    text = Path(path).read_text(encoding="utf-8")
    result = []
    index = 0
    in_string = False
    escaped = False

    while index < len(text):
        char = text[index]
        next_char = text[index + 1] if index + 1 < len(text) else ""

        if in_string:
            result.append(char)
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == "'":
                in_string = False
            index += 1
        elif char == "'":
            in_string = True
            result.append(char)
            index += 1
        elif char == "/" and next_char == "/":
            # Skip line comments
            newline = text.find("\n", index + 2)
            index = len(text) if newline == -1 else newline
        elif char == "/" and next_char == "*":
            # Skip block comments
            end = text.find("*/", index + 2)
            index = len(text) if end == -1 else end + 2
        else:
            result.append(char)
            index += 1

    return "".join(result)


def extract_matching(text, start_pos, open_char, close_char):
    """
    Given text and the position of an opening bracket,
    return (content, end_position) of the matching closing bracket.
    Handles nested brackets and quoted strings.
    """
    depth = 0
    in_string = False
    escaped = False

    for i in range(start_pos, len(text)):
        char = text[i]

        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == "'":
                in_string = False
            continue

        if char == "'":
            in_string = True
            continue

        if char == open_char:
            depth += 1
        elif char == close_char:
            depth -= 1
            if depth == 0:
                return text[start_pos + 1:i], i

    return "", len(text)


def extract_dungeon_name_and_basehealth(dungeon_block):
    """
    Extract the dungeon name and baseHealth from a dungeon definition.
    
    Pattern:
    dungeonList['Dungeon Name'] = new Dungeon('Dungeon Name', [...], {...}, baseHealth, [...], tokenCost, ...)
    
    The baseHealth is typically the 4th parameter after the name, enemyList, and lootTable.
    """
    # Extract the dungeon name from the dungeonList key
    name_match = re.search(r"dungeonList\['(.+?)'\]", dungeon_block)
    if not name_match:
        return None, None
    
    dungeon_name = name_match.group(1).replace("\\'", "'")
    
    # Find "new Dungeon(" and extract the parameters
    dungeon_marker = "new Dungeon("
    dungeon_start = dungeon_block.find(dungeon_marker)
    if dungeon_start == -1:
        return dungeon_name, None
    
    # Extract the full constructor call
    paren_pos = dungeon_start + len(dungeon_marker) - 1
    constructor_content, _ = extract_matching(dungeon_block, paren_pos, "(", ")")
    
    # Now we need to parse the parameters
    # Parameters are: name, enemyList, lootTable, baseHealth, bossList, tokenCost, difficultyRoute, ...
    
    # Split by top-level commas
    # We need to be careful about nested structures
    params = split_constructor_params(constructor_content)
    
    if len(params) >= 4:
        # baseHealth should be the 4th parameter (index 3)
        base_health_str = params[3].strip()
        try:
            base_health = int(base_health_str)
            return dungeon_name, base_health
        except ValueError:
            return dungeon_name, None
    
    return dungeon_name, None


def split_constructor_params(text):
    """
    Split constructor parameters by commas, respecting nested structures.
    """
    params = []
    current_param = []
    depth = 0
    in_string = False
    escaped = False
    
    for i, char in enumerate(text):
        if in_string:
            current_param.append(char)
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == "'":
                in_string = False
            continue
        
        if char == "'":
            in_string = True
            current_param.append(char)
            continue
        
        if char in "([{":
            depth += 1
            current_param.append(char)
        elif char in ")]}":
            depth -= 1
            current_param.append(char)
        elif char == "," and depth == 0:
            params.append("".join(current_param))
            current_param = []
        else:
            current_param.append(char)
    
    if current_param:
        params.append("".join(current_param))
    
    return params


def extract_all_dungeons(dungeon_ts_path):
    """
    Extract all dungeon definitions from Dungeon.ts
    Returns a list of (dungeon_name, minion_attack) tuples
    """
    text = read_source(dungeon_ts_path)
    
    dungeons = []
    
    # Find all dungeonList assignments
    # Pattern: dungeonList['...'] = new Dungeon(...)
    pattern = r"dungeonList\['(.+?)'\]\s*=\s*new Dungeon\("
    
    for match in re.finditer(pattern, text):
        dungeon_name = match.group(1).replace("\\'", "'")
        start_pos = match.start()
        
        # Find "new Dungeon(" starting from start_pos
        dungeon_marker_pos = text.find("new Dungeon(", start_pos)
        # The opening paren is at: dungeon_marker_pos + len("new Dungeon")
        paren_start = dungeon_marker_pos + len("new Dungeon")
        
        # Extract the full constructor call
        constructor_content, _ = extract_matching(text, paren_start, "(", ")")
        
        # Parse parameters
        params = split_constructor_params(constructor_content)
        
        # Dungeon constructor signature:
        # name, enemyList, lootTable, baseHealth, bossList, tokenCost, difficultyRoute, ...
        # baseHealth is the 4th parameter (index 3)
        if len(params) >= 4:
            base_health_str = params[3].strip()
            try:
                base_health = int(base_health_str)
                dungeons.append((dungeon_name, base_health))
            except ValueError:
                # If we can't parse it as int, skip it
                pass
    
    return dungeons


def format_dungeon_rules(dungeons):
    """
    Format the dungeons as Python code for dungeon_data.py
    """
    output_lines = ["DUNGEON_RULES = {"]
    
    for dungeon_name, base_health in dungeons:
        # Escape single quotes in dungeon names
        escaped_name = dungeon_name.replace("'", "\\'")
        output_lines.append(f"    '{escaped_name}': {{")
        output_lines.append(f"        'minion_attack': {base_health},")
        output_lines.append("    },")
    
    output_lines.append("}")
    
    return "\n".join(output_lines)


def main():
    """Main entry point"""
    if not DUNGEONS_PATH.exists():
        print(f"Error: Dungeon.ts not found at {DUNGEONS_PATH}")
        return
    
    print("Extracting dungeon data from Dungeon.ts...")
    dungeons = extract_all_dungeons(DUNGEONS_PATH)
    
    if not dungeons:
        print("No dungeons found!")
        return
    
    print(f"Found {len(dungeons)} dungeons")
    
    # Generate output
    output = format_dungeon_rules(dungeons)
    
    # Save to file
    OUTPUT_PATH.write_text(output, encoding="utf-8")
    print(f"\nOutput saved to: {OUTPUT_PATH}")
    
    # Also print to console
    print("\n" + "=" * 60)
    print(output)
    print("=" * 60)


if __name__ == "__main__":
    main()
