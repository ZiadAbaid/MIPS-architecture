# Test Program 2 - ELCT707 Milestone 1 (Hazard-Free)
# Covers: addi (negative imm), ori, xori, andi (bit 15 = 1), nor, sra (negative),
#         sw, lw, beq (not taken & taken), and j.

main:
    addi $t0, $zero, -12        # 0x00: $t0 = 0xFFFFFFF4 (-12)
    ori  $t1, $zero, 0x00FF     # 0x04: $t1 = 0x000000FF
    xori $t2, $zero, 0xF0F0     # 0x08: $t2 = 0x0000F0F0 (zero-extended)
    andi $t3, $t0, 0x800F       # 0x0C: $t3 = 0xFFFFFFF4 & 0x0000800F = 0x00008004
    ori  $t4, $t1, 0x0F00       # 0x10: $t4 = 0x000000FF | 0x00000F00 = 0x00000FFF
    xori $t5, $t2, 0xFFFF       # 0x14: $t5 = 0x0000F0F0 ^ 0x0000FFFF = 0x00000F0F
    nop                         # 0x18: 2nd spacing instruction before $t4 read
    nor  $t6, $t3, $t4          # 0x1C: $t6 = ~(0x00008004 | 0x00000FFF) = 0xFFFF7000
    sra  $t7, $t0, 2            # 0x20: $t7 = 0xFFFFFFF4 >>> 2 = 0xFFFFFFFD (-3)
    nop                         # 0x24: 2nd spacing instruction before $t6 store
    sw   $t6, 16($zero)         # 0x28: Mem[16] (word 4) = 0xFFFF7000
    sw   $t5, 20($zero)         # 0x2C: Mem[20] (word 5) = 0x00000F0F
    lw   $s0, 16($zero)         # 0x30: $s0 = Mem[16] = 0xFFFF7000
    lw   $s1, 20($zero)         # 0x34: $s1 = Mem[20] = 0x00000F0F
    nop                         # 0x38: spacing after lw
    nop                         # 0x3C: spacing after lw (2 instructions after $s1)
    beq  $s0, $s1, skip_err     # 0x40: NOT TAKEN (0xFFFF7000 != 0x00000F0F)
    nop                         # 0x44: mandatory beq slot 1
    nop                         # 0x48: mandatory beq slot 2
    nop                         # 0x4C: mandatory beq slot 3

skip_err:
    addi $s2, $zero, 1          # 0x50: executes (untaken branch) -> $s2 = 1
    nop                         # 0x54: spacing before branch read
    nop                         # 0x58: spacing before branch read
    beq  $s0, $t6, target_ok    # 0x5C: TAKEN (0xFFFF7000 == 0xFFFF7000) -> PC = 0x70
    nop                         # 0x60: mandatory beq slot 1
    nop                         # 0x64: mandatory beq slot 2
    nop                         # 0x68: mandatory beq slot 3
    addi $s2, $zero, 99         # 0x6C: SKIPPED by taken beq ($s2 stays 1)

target_ok:
    addi $s3, $zero, 7          # 0x70: executes -> $s3 = 7
    j    finish                 # 0x74: TAKEN jump -> PC = 0x80
    nop                         # 0x78: mandatory j slot 1
    addi $s3, $zero, 88         # 0x7C: SKIPPED by j ($s3 stays 7)

finish:
    sw   $s3, 24($zero)         # 0x80: Mem[24] (word 6) = 7