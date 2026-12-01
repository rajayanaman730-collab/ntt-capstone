// Box.asm (K = 24)
// Starting Row = 24 (Base: 16384 + 768 = 17152)
// Height = 20 rows (24 to 43)
// Width = 16 pixels (1 word)

(MAIN_LOOP)
    @KBD
    D=M

    @SET_BLACK
    D;JNE

    @color
    M=0
    @START_DRAW
    0;JMP

(SET_BLACK)
    @color
    M=-1

(START_DRAW)
    @20
    D=A
    @row_counter
    M=D

    // Starting address: SCREEN + 768 = 17152 (Row 24)
    @SCREEN
    D=A
    @768
    D=D+A
    @row_start
    M=D

(ROW_LOOP)
    @row_counter
    D=M
    @MAIN_LOOP
    D;JEQ

    // Draw 1 word (16 pixels)
    @row_start
    D=M
    @pixel_ptr
    M=D
    @color
    D=M
    @pixel_ptr
    A=M
    M=D

    // Move to next row: row_start += 32
    @32
    D=A
    @row_start
    D=D+M
    @row_start
    M=D

    @row_counter
    M=M-1

    @ROW_LOOP
    0;JMP