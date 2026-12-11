# Test Program 1 (hazards.asm) - ELCT707 Milestone 2
# Zero nops: covers all 15 hazard cases in Spec S3.3.
# All dependencies and expected register/memory results are documented inline.

main:
    # --- Setup ---
    addi $t0, $zero, 10        # 0x00: $t0 = 10
    addi $t1, $zero, 3         # 0x04: $t1 = 3

    # --- Case 1: RAW, 1 instruction apart (0 stalls) ---
    add  $t2, $t0, $t1         # 0x08: $t2 = 13 (RAW $t0 2 apart -> FAE=01, $t1 1 apart -> FBE=10)
    sub  $t3, $t2, $t1         # 0x0C: $t3 = 10 (Case 1: RAW $t2 1 apart -> FAE=10, 0 stalls)

    # --- Case 2: RAW, 2 instructions apart (0 stalls) ---
    ori  $t4, $zero, 5         # 0x10: $t4 = 5
    add  $t5, $t3, $t4         # 0x14: $t5 = 15 (Case 2: RAW $t3 2 apart -> FAE=01; RAW $t4 1 apart -> FBE=10, 0 stalls)

    # --- Case 3: RAW, 3 instructions apart (0 stalls, regfile falling-edge write) ---
    addi $t6, $zero, 7         # 0x18: $t6 = 7
    addi $t7, $zero, 2         # 0x1C: $t7 = 2
    add  $s0, $t5, $t7         # 0x20: $s0 = 17 (Case 3: RAW $t5 3 apart -> regfile WB; RAW $t7 1 apart -> FBE=10)

    # --- Case 4: Store data forwarding (0 stalls) ---
    sw   $s0, 4($zero)         # 0x24: Mem[4] = 17 (Case 4: RAW $s0 1 apart -> FBE=10 into WriteDataE)
    sw   $t4, 8($zero)         # 0x28: Mem[8] = 5  (non-zero word used later by Case 12)

    # --- Case 5: Load-use hazard (1 stall) ---
    lw   $s1, 4($zero)         # 0x2C: $s1 = Mem[4] = 17
    add  $s2, $s1, $t1         # 0x30: $s2 = 20 (Case 5: Load-use on $s1 -> 1 stall + FAE=01)

    # --- Case 6: beq after an ALU instruction (1 stall, not taken) ---
    addi $s3, $zero, 9         # 0x34: $s3 = 9
    beq  $s3, $t0, bad_c6      # 0x38: NOT TAKEN (9 != 10) (Case 6: beq 1 after ALU $s3 -> 1 stall)
    addi $s4, $zero, 1         # 0x3C: $s4 = 1

bad_c6:
    # --- Case 7: beq, ALU instruction 2 before (0 stalls, ForwardAD=1, not taken) ---
    addi $s5, $zero, 10        # 0x40: $s5 = 10
    addi $s6, $zero, 4         # 0x44: $s6 = 4
    beq  $s5, $s3, bad_c7      # 0x48: NOT TAKEN (10 != 9) (Case 7: $s5 ALU 2 before -> FAD=1, 0 stalls)
    addi $s4, $s4, 1           # 0x4C: $s4 = 2

bad_c7:
    # --- Case 10: Taken beq (1 flush bubble) ---
    beq  $s5, $t0, ok_c10      # 0x50: TAKEN (10 == 10) (Case 10: FlushD clears 0x54, 1 bubble)
    addi $s4, $zero, 99        # 0x54: FLUSHED (must not execute)

ok_c10:
    addi $s4, $s4, 1           # 0x58: $s4 = 3

    # --- Case 8: beq immediately after lw (2 stalls, not taken) ---
    lw   $t8, 8($zero)         # 0x5C: $t8 = Mem[8] = 5
    beq  $t8, $t0, bad_c8      # 0x60: NOT TAKEN (5 != 10) (Case 8: lw in EX then MEM -> 2 stalls)
    addi $s4, $s4, 1           # 0x64: $s4 = 4

bad_c8:
    # --- Case 9: beq, lw 2 instructions before (1 stall, ForwardAD=1, not taken) ---
    lw   $t9, 4($zero)         # 0x68: $t9 = Mem[4] = 17
    addi $s7, $zero, 6         # 0x6C: $s7 = 6
    beq  $t9, $t0, bad_c9      # 0x70: NOT TAKEN (17 != 10) (Case 9: lw in MEM -> 1 stall + FAD=1)
    addi $s4, $s4, 1           # 0x74: $s4 = 5

bad_c9:
    # --- Case 11: j (1 flush bubble) ---
    j    ok_c11                # 0x78: TAKEN JUMP (Case 11: FlushD clears 0x7C, 1 bubble)
    addi $s4, $zero, 88        # 0x7C: FLUSHED (must not execute)

ok_c11:
    addi $s4, $s4, 1           # 0x80: $s4 = 6

    # --- Case 15: mac then mac (0 stalls) ---
    mac  $a0, $t1, $t4, 0      # 0x84: ACC = 3*5 = 15, $a0 = 15 (new sum)
    mac  $a1, $t7, $s7, 1      # 0x88: ACC = 15 + 2*6 = 27, $a1 = 27 (Case 15: back-to-back mac, 0 stalls)

    # --- Case 12: lw (non-zero address/data) then mac (1 stall) ---
    lw   $a2, 8($zero)         # 0x8C: $a2 = Mem[8] = 5 (non-zero data catches double-accumulate bug)
    mac  $a3, $t1, $a2, 1      # 0x90: ACC = 27 + 3*5 = 42, $a3 = 42 (Case 12: lw->mac on $a2 -> 1 stall)

    # --- Case 13: mac then instruction that uses rd (0 stalls) ---
    add  $v0, $a3, $t0         # 0x94: $v0 = 42 + 10 = 52 (Case 13: RAW $a3 1 apart -> FAE=10, 0 stalls)

    # --- Case 14: mac then sw of rd (0 stalls) ---
    mac  $v1, $t7, $t4, 1      # 0x98: ACC = 42 + 2*5 = 52, $v1 = 52
    sw   $v1, 12($zero)        # 0x9C: Mem[12] = 52 (Case 14: RAW $v1 1 apart -> FBE=10, 0 stalls)
