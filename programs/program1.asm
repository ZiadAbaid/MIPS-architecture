# Test program 1 (ELCT707 Milestone 1 specification §3.8)
# Expected: $t0=5, $t1=10, $t2=15, $t3=5, $t4=0, $t5=15, $t6=15, $t7=40, $s0=5, $s1=5
addi $t0, $zero, 5
addi $t1, $zero, 10
nop
nop
add  $t2, $t0, $t1
sub  $t3, $t1, $t0
and  $t4, $t0, $t1
or   $t5, $t0, $t1
xor  $t6, $t0, $t1
sll  $t7, $t1, 2
srl  $s0, $t1, 1
sra  $s1, $t1, 1
