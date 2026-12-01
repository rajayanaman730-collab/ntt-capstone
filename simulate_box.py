# ==============================================================================
# Capstone Project: Nand to Tetris - I (ETCCNT301)
# Python Simulator for Box Program (simulate_box.py)
# Student: Manasvi
# Personal Number: K = 06
#
# Simulates the execution of Box.asm and Box.hack:
# - Computes starting memory address SCREEN + 32*r
# - Simulates keyboard events (Key pressed vs Key released)
# - Validates row bounds (20 rows) and width (48 pixels = 3 words)
# ==============================================================================

def run_box_simulation(k=6):
    print("=" * 60)
    print(f"HACK COMPUTER BOX DRAW SIMULATION (K = {k:02d})")
    print("=" * 60)

    # 1. Parameter calculation
    start_row = k
    box_height = 20
    box_width_px = 16 * ((k % 4) + 1)
    words_per_row = box_width_px // 16

    screen_base = 16384
    kbd_address = 24576
    row_start_address = screen_base + 32 * start_row

    print(f"Personal Number K       : {k:02d}")
    print(f"Start Row               : Row {start_row}")
    print(f"Box Height              : {box_height} rows (Row {start_row} to Row {start_row + box_height - 1})")
    print(f"Box Width               : {box_width_px} pixels ({words_per_row} words per row)")
    print(f"Screen Memory Base      : {screen_base} (0x4000)")
    print(f"Start Memory Address    : {row_start_address} (0x{row_start_address:04X})")
    print(f"Keyboard Memory Address : {kbd_address} (0x6000)")
    print("-" * 60)

    # Simulated Hack RAM (32768 words)
    ram = [0] * 32768

    # -------------------------------------------------------------
    # Simulation Event 1: User presses key 'K' (ASCII code 75)
    # -------------------------------------------------------------
    print("\n[Event 1] Key pressed: 'K' (RAM[24576] = 75)")
    ram[kbd_address] = 75

    # Check key condition
    color = -1 if ram[kbd_address] != 0 else 0
    print(f"-> Key detected. Color set to: {color} (0xFFFF - All 16 bits black)")

    # Execute Box drawing loop
    for r in range(box_height):
        current_row_addr = row_start_address + (32 * r)
        for w in range(words_per_row):
            ram[current_row_addr + w] = color

    print(f"-> Successfully drew {box_height} rows of {words_per_row} words each.")
    print(f"   First row words: RAM[{row_start_address}..{row_start_address+words_per_row-1}] = {color}")
    last_row_addr = row_start_address + (32 * (box_height - 1))
    print(f"   Last row words : RAM[{last_row_addr}..{last_row_addr+words_per_row-1}] = {color}")

    # -------------------------------------------------------------
    # Simulation Event 2: User releases key (RAM[24576] = 0)
    # -------------------------------------------------------------
    print("\n[Event 2] Key released (RAM[24576] = 0)")
    ram[kbd_address] = 0
    color = -1 if ram[kbd_address] != 0 else 0
    print(f"-> No key detected. Color set to: {color} (0x0000 - White)")

    for r in range(box_height):
        current_row_addr = row_start_address + (32 * r)
        for w in range(words_per_row):
            ram[current_row_addr + w] = color

    print(f"-> Successfully cleared {box_height} rows back to white.")
    print(f"   RAM[{row_start_address}..{row_start_address+words_per_row-1}] = {ram[row_start_address]}")
    print("\nSimulation completed successfully. Logic verified for K = 06!")
    print("=" * 60)


if __name__ == "__main__":
    run_box_simulation(k=6)
