================================================================================
ELCT707 Microcomputer Applications — Project Milestone 2
5-Stage Pipelined MIPS32 Processor with Hazard Unit, Forwarding, Stalling & MAC
================================================================================

Student Design Team:
- Amr Ahmed Mohamed Elmadawy — ID: 61-10320 (Tutorial T-05)
- Ziad Ahmed                 — ID: 61-36390 (Tutorial T-05)

Instructional Team:
- Lecturer: Dr. Sarah Azzam
- Teaching Assistant: Eng. Mostafa Elshimy

Academic Institution:
- German University in Cairo (GUC)
- Faculty of Information Engineering and Technology
- Submission Date: 12 December 2026


================================================================================
1. REPOSITORY STRUCTURE & DIRECTORY OVERVIEW
================================================================================

├── src/                         RTL Verilog source files (20 modules total)
│   ├── adder.v                  32-bit combinational adder (PC+4, branch target)
│   ├── alu.v                    32-bit ALU (9 operations)
│   ├── alu_dec.v                ALU decoder (4-bit ALUControl)
│   ├── control_unit.v           Unified decode control unit (exposes MACD)
│   ├── datapath.v               M2 5-stage datapath (early ID branch, mux3, MAC)
│   ├── dmem.v                   64-word data memory (with MEMFILE $readmemh)
│   ├── ex_mem.v                 EX/MEM pipeline register
│   ├── hazard_unit.v            Combinational hazard detection, forwarding & stalling
│   ├── id_ex.v                  ID/EX pipeline register (FlushE sync clear + MACE)
│   ├── if_id.v                  IF/ID pipeline register (StallD hold + FlushD clear)
│   ├── imem.v                   64-word instruction memory ($readmemh)
│   ├── mac_unit.v               EX-stage signed 32x32 multiply-accumulate unit (ACC)
│   ├── main_dec.v               Main opcode decoder (adds opcode 6'b011100 mac)
│   ├── mem_wb.v                 MEM/WB pipeline register
│   ├── mips.v                   Top-level processor (IMEM_FILE, DMEM_FILE, MACD)
│   ├── mux2.v                   Parameterized 2-to-1 mux (32-bit & 5-bit)
│   ├── mux3.v                   Parameterized 3-to-1 EX forwarding mux
│   ├── pc_reg.v                 32-bit PC register (StallF hold + async reset)
│   ├── regfile.v                32x32 register file (negedge write, dual async read)
│   ├── signext.v                Sign / zero immediate extension
│   └── sl2.v                    Shift-left-by-2 word alignment
│
├── tb/                          Self-checking Verilog testbenches (21 total)
│   ├── tb_adder.v               tb_alu.v               tb_alu_dec.v
│   ├── tb_control_unit.v        tb_datapath.v          tb_dmem.v
│   ├── tb_ex_mem.v              tb_hazard_unit.v       tb_id_ex.v
│   ├── tb_if_id.v               tb_imem.v              tb_mac_unit.v
│   ├── tb_main_dec.v            tb_mem_wb.v            tb_mips.v
│   ├── tb_mux2.v                tb_mux3.v              tb_pc_reg.v
│   ├── tb_regfile.v             tb_signext.v           tb_sl2.v
│
├── programs/                    Test programs (.asm, .hex, data init .hex)
│   ├── hazards.asm / .hex       Test Program 1: all 15 hazard cases (0 nops)
│   ├── conv.asm / .hex          Test Program 2: 1-D convolution loop (0 nops)
│   ├── conv_data.hex            Data memory init for conv (x[0..7], h[0..3])
│   ├── program1.asm / .hex      Milestone 1 regression program 1
│   ├── program2.asm / .hex      Milestone 1 regression program 2
│   └── imem_test.hex            4-word test vector for tb_imem
│
├── waves/
│   ├── m2/                      20 Vivado 2025.2 GUI waveform screenshots (M2)
│   └── m2_mips.wcfg             Vivado waveform configuration file
│
├── report/
│   ├── report.pdf               Complete Milestone 2 Technical Report (20 pages)
│   ├── architecture_m2_diagram.svg  Full M2 5-stage architecture vector diagram
│   ├── ex_stage_mac_diagram.svg     Updated EX-stage MAC + exmux diagram
│   ├── tb_mips_hazards.txt      Verbatim console simulation log for hazards
│   └── tb_mips_conv.txt         Verbatim console simulation log for conv
│
├── README.txt                   This file (setup, simulation & verification guide)
└── README.md                    Quick-start repository summary


================================================================================
2. CONFIGURATION OF $readmemh PATHS (DIR PARAMETER — 3 FILES)
================================================================================

Three testbenches load `.hex` files from `programs/` via Verilog `$readmemh`:
  1. `tb/tb_mips.v`  (loads `hazards.hex`, `conv.hex`, `conv_data.hex`, `program1.hex`, `program2.hex`)
  2. `tb/tb_imem.v`  (loads `imem_test.hex`)
  3. `tb/tb_dmem.v`  (loads `conv_data.hex`)

IMPORTANT PATH RULES:
- Use FORWARD SLASHES (`/`) even on Windows (e.g. `C:/path/to/programs/`).
- `DIR` must end with a trailing forward slash (`/`).

If running from another folder or laptop, update `localparam DIR = "...";` in
all THREE files (`tb/tb_mips.v`, `tb/tb_imem.v`, `tb/tb_dmem.v`) to point to
your local `programs/` directory before compiling.


================================================================================
3. PROGRAM SELECTION IN tb_mips.v
================================================================================

`tb/tb_mips.v` supports all four programs via compile-time macros:
- Default (no macro)    : runs `program1.hex` (Milestone 1 regression)
- `-d PROG2`            : runs `program2.hex` (Milestone 1 regression)
- `-d PROG_HAZARDS`     : runs `hazards.hex`  (Milestone 2 Test Program 1)
- `-d PROG_CONV`        : runs `conv.hex` + `conv_data.hex` (Milestone 2 Test Program 2)


================================================================================
4. RUNNING SIMULATIONS VIA VIVADO CLI (BATCH MODE)
================================================================================

Setup Vivado CLI in PowerShell (tested on AMD Vivado 2025.2):
  $env:PATH = "C:\AMDDesignTools\2025.2\Vivado\bin;" + $env:PATH

A. Run leaf testbenches (example: tb_hazard_unit, tb_mac_unit, tb_mux3):
  xvlog src/hazard_unit.v tb/tb_hazard_unit.v
  xelab tb_hazard_unit -s sim_hz
  xsim sim_hz -R

  xvlog src/mac_unit.v tb/tb_mac_unit.v
  xelab tb_mac_unit -s sim_mac
  xsim sim_mac -R

  xvlog src/mux3.v tb/tb_mux3.v
  xelab tb_mux3 -s sim_mux3
  xsim sim_mux3 -R

B. Run Test Program 1 — Hazards (hazards.hex):
  xvlog -d PROG_HAZARDS (Get-ChildItem src/*.v | Select -Expand FullName) tb/tb_mips.v
  xelab tb_mips -s sim_hazards
  xsim sim_hazards -R

C. Run Test Program 2 — 1-D Convolution (conv.hex + conv_data.hex):
  xvlog -d PROG_CONV (Get-ChildItem src/*.v | Select -Expand FullName) tb/tb_mips.v
  xelab tb_mips -s sim_conv
  xsim sim_conv -R

D. Run Milestone 1 regressions (program1 / program2):
  xvlog (Get-ChildItem src/*.v | Select -Expand FullName) tb/tb_mips.v
  xelab tb_mips -s sim_p1
  xsim sim_p1 -R

  xvlog -d PROG2 (Get-ChildItem src/*.v | Select -Expand FullName) tb/tb_mips.v
  xelab tb_mips -s sim_p2
  xsim sim_p2 -R


================================================================================
5. RUNNING SIMULATIONS IN VIVADO GUI
================================================================================

1. Add `src/*.v` as Design Sources and `tb/*.v` as Simulation Sources (`sim_1`).
2. Right-click any leaf testbench (`tb_hazard_unit.v`, `tb_mac_unit.v`, etc.)
   -> "Set as Top" -> "Run Behavioral Simulation".
3. For top-level `tb_mips.v`:
   - Set `tb_mips.v` as Top.
   - In Simulation Settings -> Compilation -> "More Options", add `-d PROG_HAZARDS`
     or `-d PROG_CONV` (or `-d PROG2`, or omit for `program1`).
   - Run Behavioral Simulation and load `waves/m2_mips.wcfg` to inspect `PCF`,
     `InstrD`, stage control bits, `Forward*`, `Stall*`, `Flush*`, `MACE`, `ACC`,
     and `dbg_y0..dbg_y4` (`Mem[64..80]`).


================================================================================
6. VERIFICATION SUMMARY (AMD VIVADO 2025.2)
================================================================================

- Unit & Subsystem Testbenches : 20 / 20 PASS (0 warnings, 0 errors)
- tb_mips (program1)           : PASS (12 instrs, 16 cycles, 0 stalls, 0 flushes, CPI 1.3333)
- tb_mips (program2)           : PASS (27 instrs, 33 cycles, 0 stalls, 2 flushes, CPI 1.2222)
- tb_mips (hazards)            : PASS (38 instrs, 50 cycles, 6 stalls, 2 flushes, CPI 1.3158)
- tb_mips (conv)               : PASS (72 instrs, 106 cycles, 25 stalls, 5 flushes, CPI 1.4722)
                                 Mem[64..80] = {9, 14, 19, 24, 29}
================================================================================
