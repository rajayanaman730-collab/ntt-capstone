import sys
import os

# Predefined Symbols
PREDEFINED_SYMBOLS = {
    'SP': 0, 'LCL': 1, 'ARG': 2, 'THIS': 3, 'THAT': 4,
    'R0': 0, 'R1': 1, 'R2': 2, 'R3': 3, 'R4': 4,
    'R5': 5, 'R6': 6, 'R7': 7, 'R8': 8, 'R9': 9,
    'R10': 10, 'R11': 11, 'R12': 12, 'R13': 13, 'R14': 14, 'R15': 15,
    'SCREEN': 16384,
    'KBD': 24576
}

# Computation bit mapping (a-bit + 6 comp bits)
COMP_TABLE = {
    '0':   '0101010',
    '1':   '0111111',
    '-1':  '0111010',
    'D':   '0001100',
    'A':   '0110000',
    '!D':  '0001101',
    '!A':  '0110001',
    '-D':  '0001111',
    '-A':  '0110011',
    'D+1': '0011111',
    'A+1': '0110111',
    'D-1': '0001110',
    'A-1': '0110010',
    'D+A': '0000010',
    'D-A': '0010011',
    'A-D': '0000111',
    'D&A': '0000000',
    'D|A': '0010101',
    'M':   '1110000',
    '!M':  '1110001',
    '-M':  '1110011',
    'M+1': '1110111',
    'M-1': '1110010',
    'D+M': '1000010',
    'D-M': '1010011',
    'M-D': '1000111',
    'D&M': '1000000',
    'D|M': '1010101'
}

# Destination bit mapping
DEST_TABLE = {
    None:  '000',
    '':    '000',
    'M':   '001',
    'D':   '010',
    'MD':  '011',
    'DM':  '011',
    'A':   '100',
    'AM':  '101',
    'AD':  '110',
    'AMD': '111',
    'ADM': '111'
}

# Jump bit mapping
JUMP_TABLE = {
    None:  '000',
    '':    '000',
    'JGT': '001',
    'JEQ': '010',
    'JGE': '011',
    'JLT': '100',
    'JNE': '101',
    'JLE': '110',
    'JMP': '111'
}

def clean_line(line):
    # Remove comments and leading/trailing whitespace
    line = line.split('//')[0].strip()
    return line

def assemble(asm_filepath):
    with open(asm_filepath, 'r') as f:
        raw_lines = f.readlines()

    # Pass 1: Handle Labels and determine ROM addresses
    symbol_table = PREDEFINED_SYMBOLS.copy()
    user_symbols = {}  # Tracks user-defined labels and variables for K mod 3 == 0

    instructions = []
    rom_address = 0

    for line in raw_lines:
        line = clean_line(line)
        if not line:
            continue
        if line.startswith('(') and line.endswith(')'):
            label = line[1:-1].strip()
            symbol_table[label] = rom_address
            user_symbols[label] = rom_address
        else:
            instructions.append(line)
            rom_address += 1

    # Pass 2: Translate instructions to 16-bit binary
    next_variable_address = 16
    binary_lines = []

    for line in instructions:
        if line.startswith('@'):
            # A-instruction
            value_str = line[1:].strip()
            if value_str.isdigit():
                address = int(value_str)
            else:
                if value_str not in symbol_table:
                    symbol_table[value_str] = next_variable_address
                    user_symbols[value_str] = next_variable_address
                    next_variable_address += 1
                address = symbol_table[value_str]
            binary_line = f"{address:016b}"
            binary_lines.append(binary_line)
        else:
            # C-instruction: dest=comp;jump
            dest = None
            jump = None

            if '=' in line:
                dest, remainder = line.split('=', 1)
                dest = dest.strip()
            else:
                remainder = line

            if ';' in remainder:
                comp, jump = remainder.split(';', 1)
                comp = comp.strip()
                jump = jump.strip()
            else:
                comp = remainder.strip()

            comp_bits = COMP_TABLE.get(comp, '0000000')
            dest_bits = DEST_TABLE.get(dest, '000')
            jump_bits = JUMP_TABLE.get(jump, '000')

            binary_line = f"111{comp_bits}{dest_bits}{jump_bits}"
            binary_lines.append(binary_line)

    # Output .hack file
    base_name = os.path.splitext(asm_filepath)[0]
    hack_filepath = f"{base_name}.hack"
    with open(hack_filepath, 'w') as f:
        for b in binary_lines:
            f.write(b + '\n')

    # Extra Feature for K mod 3 == 0:
    # Save all labels and variables with their addresses in symbols.txt
    symbols_filepath = os.path.join(os.path.dirname(asm_filepath) or '.', 'symbols.txt')
    with open(symbols_filepath, 'w') as f:
        f.write("# Symbol Table (Labels and Variables)\n")
        f.write(f"{'Symbol':<20} {'Address (Decimal)':<20} {'Address (Hex)':<10}\n")
        f.write("-" * 55 + "\n")
        for sym, addr in sorted(user_symbols.items(), key=lambda x: x[1]):
            f.write(f"{sym:<20} {addr:<20} 0x{addr:04X}\n")

    print(f"[SUCCESS] Assembled {asm_filepath} -> {hack_filepath}")
    print(f"[SUCCESS] Extra Feature (K mod 3 == 0): Saved {len(user_symbols)} user symbols to {symbols_filepath}")
    return hack_filepath

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python assembler.py <file.asm>")
        sys.exit(1)
    assemble(sys.argv[1])
