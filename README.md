# mips_m1: ELCT707 Project Milestone 1, pipelined MIPS32

- `src/`      one Verilog module per file (`<module>.v`)
- `tb/`       one testbench per module (`tb_<module>.v`), plus `tb_mips.v`
- `programs/` `.asm` and `.hex` files (program1, program2, debug and edge programs)
- `waves/`    waveform screenshots (`<module>.png`, `top_program1.png`, `top_program2.png`)
- `report/`   the report (`report.pdf`)

Clone to exactly `C:\mips_m1` on both laptops so `$readmemh` paths match.
Vivado projects live outside the repo (`C:\vivado\mips_m1_A`, `C:\vivado\mips_m1_B`) and are never committed.
Commit messages: `A: signext + tb_signext PASS`, `B: alu + tb_alu PASS`.
