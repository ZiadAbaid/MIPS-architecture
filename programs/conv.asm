# Test Program 2 (conv.asm) - ELCT707 Milestone 2
# 1-D Convolution: y[n] = sum_{k=0..3} x[n+k]*h[k] for n = 0..4 (zero nops).
# Preloaded data memory (conv_data.hex):
#   x[0..7] = {1,2,3,4,5,6,7,8} at bytes 0..28
#   h[0..3] = {2,1,3,-1}        at bytes 32..44
# Expected output in data memory:
#   y[0..4] = {9, 14, 19, 24, 29} at bytes 64..80 (words 16..20)

main:
    # --- Load 4-tap kernel h[0..3] ---
    lw   $t4, 32($zero)        # 0x00: $t4 = h[0] = 2
    lw   $t5, 36($zero)        # 0x04: $t5 = h[1] = 1
    lw   $t6, 40($zero)        # 0x08: $t6 = h[2] = 3
    lw   $t7, 44($zero)        # 0x0C: $t7 = h[3] = -1

    # --- Initialize pointers and loop bound ---
    addi $s0, $zero, 0         # 0x10: $s0 = x byte offset (0, 4, 8, 12, 16)
    addi $s1, $zero, 64        # 0x14: $s1 = y byte address (64, 68, 72, 76, 80)
    addi $s2, $zero, 20        # 0x18: $s2 = loop end byte offset (5 outputs * 4 = 20)

loop:
    # --- Tap 0: acc = 0 starts new sum ---
    lw   $t0, 0($s0)           # 0x1C: $t0 = x[n+0]
    mac  $s3, $t0, $t4, 0      # 0x20: ACC = x[n+0]*h[0] (Case 12: lw->mac on $t0 -> 1 stall)

    # --- Tap 1: acc = 1 accumulates ---
    lw   $t1, 4($s0)           # 0x24: $t1 = x[n+1]
    mac  $s3, $t1, $t5, 1      # 0x28: ACC += x[n+1]*h[1] (Case 12: lw->mac on $t1 -> 1 stall)

    # --- Tap 2: acc = 1 accumulates ---
    lw   $t2, 8($s0)           # 0x2C: $t2 = x[n+2]
    mac  $s3, $t2, $t6, 1      # 0x30: ACC += x[n+2]*h[2] (Case 12: lw->mac on $t2 -> 1 stall)

    # --- Tap 3: acc = 1 accumulates ---
    lw   $t3, 12($s0)          # 0x34: $t3 = x[n+3]
    mac  $s3, $t3, $t7, 1      # 0x38: ACC += x[n+3]*h[3] (Case 12: lw->mac on $t3 -> 1 stall)

    # --- Store output y[n] and advance pointers ---
    sw   $s3, 0($s1)           # 0x3C: Mem[64+4n] = y[n] (Case 14: mac->sw $s3 -> FBE=10, 0 stalls)
    addi $s1, $s1, 4           # 0x40: y ptr += 4
    addi $s0, $s0, 4           # 0x44: x offset += 4

    # --- Loop control ---
    beq  $s0, $s2, done        # 0x48: Case 6 (beq after ALU $s0 -> 1 stall); Case 10 on n=4 (1 flush)
    j    loop                  # 0x4C: Case 11 (j -> 1 flush on n=0..3); flushed when beq taken

done:
    add  $s4, $s3, $zero       # 0x50: $s4 = y[4] = 29 (final sentinel)
