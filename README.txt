================================================================================
ELCT707 Microcomputer Applications — Project Milestone 1
5-Stage Pipelined MIPS32 Processor (Verilog HDL)
================================================================================

Student Design Team:
- Amr Ahmed Mohamed Elmadawy — ID: 61-10320 (Tutorial T-05)
- Ziad Ahmed — ID: 61-36390 (Tutorial T-05)

Instructional Team:
- Lecturer: Dr. Sarah Azzam
- Teaching Assistant: Eng. Mostafa Elshimy

Academic Institution:
- German University in Cairo (GUC)
- Faculty of Information Engineering and Technology
- Submission Date: 23 November 2026


================================================================================
1. REPOSITORY STRUCTURE & DIRECTORY OVERVIEW
================================================================================

The repository is organized strictly in compliance with Milestone 1 specifications:

├── src/                         RTL Verilog source files (one module per file)
│   ├── adder.v                  32-bit combinational adder (PC+4, branch target)
│   ├── alu.v                    32-bit arithmetic logic unit (9 operations)
│   ├── alu_dec.v                ALU decoder (generates 4-bit ALUControl)
│   ├── control_unit.v           Unified control unit (main_dec + alu_dec)
│   ├── datapath.v               Structural datapath integrating all pipeline stages
│   ├── dmem.v                   64-word data memory (synchronous write, async read)
│   ├── ex_mem.v                 EX/MEM pipeline register
│   ├── id_ex.v                  ID/EX pipeline register
│   ├── if_id.v                  IF/ID pipeline register
│   ├── imem.v                   64-word instruction memory (hex file initialized)
│   ├── main_dec.v               Main opcode decoder
│   ├── mem_wb.v                 MEM/WB pipeline register
│   ├── mips.v                   Top-level pipelined processor (datapath + control)
│   ├── mux2.v                   Parameterized 2-to-1 multiplexer (32-bit & 5-bit)
│   ├── pc_reg.v                 32-bit program counter register (posedge clk, async rst)
│   ├── regfile.v                32x32 register file (falling-edge write, dual read)
│   ├── signext.v                Immediate extension unit (sign-extend & zero-extend)
│   └── sl2.v                    Shift-left-by-2 unit (word offset alignment)
│
├── tb/                          Self-checking testbenches (18 total testbenches)
│   ├── tb_adder.v               Self-checking testbench for 32-bit adder
│   ├── tb_alu.v                 Self-checking testbench for 32-bit ALU
│   ├── tb_alu_dec.v             Self-checking testbench for ALU decoder
│   ├── tb_control_unit.v        Self-checking testbench for unified control unit
│   ├── tb_datapath.v            Integration testbench for datapath
│   ├── tb_dmem.v                Self-checking testbench for data memory
│   ├── tb_ex_mem.v              Self-checking testbench for EX/MEM register
│   ├── tb_id_ex.v               Self-checking testbench for ID/EX register
│   ├── tb_if_id.v               Self-checking testbench for IF/ID register
│   ├── tb_imem.v                Self-checking testbench for instruction memory
│   ├── tb_main_dec.v            Self-checking testbench for main decoder
│   ├── tb_mem_wb.v              Self-checking testbench for MEM/WB register
│   ├── tb_mips.v                Top-level testbench executing program1 & program2
│   ├── tb_mux2.v                Self-checking testbench for 2-to-1 mux
│   ├── tb_pc_reg.v              Self-checking testbench for PC register
│   ├── tb_regfile.v             Self-checking testbench for register file
│   ├── tb_signext.v             Self-checking testbench for extension unit
│   └── tb_sl2.v                 Self-checking testbench for shift-left-2 unit
│
├── programs/                    Test programs (assembly, machine code, and listings)
│   ├── program1.asm             MIPS assembly source for Test Program 1
│   ├── program1.hex             Assembled 32-bit hex machine code for Test Program 1
│   ├── program2.asm             MIPS assembly source for Test Program 2
│   ├── program2.hex             Assembled 32-bit hex machine code for Test Program 2
│   ├── imem_test.hex            Dedicated 4-instruction test vector for tb_imem
│   └── README.md                Assembly program specification and hazard spacing rules
│
├── waves/                       Simulation waveform screenshot captures (30 PNGs)
│   ├── adder/                   Waveform for tb_adder
│   ├── alu/                     Waveform for tb_alu (9 operations, Zero flag)
│   ├── alu_dec/                 Waveform for tb_alu_dec
│   ├── control_unit/            Waveform for tb_control_unit
│   ├── datapath/                Waveform for tb_datapath multi-stage execution
│   ├── dmem/                    Waveforms for tb_dmem (write, protect, boundary read)
│   ├── ex_mem/                  Waveform for tb_ex_mem
│   ├── id_ex/                   Waveform for tb_id_ex
│   ├── if_id/                   Waveform for tb_if_id
│   ├── imem/                    Waveform for tb_imem
│   ├── main_dec/                Waveform for tb_main_dec
│   ├── mem_wb/                  Waveform for tb_mem_wb
│   ├── mux2/                    Waveform for tb_mux2
│   ├── pc_reg/                  Waveforms for tb_pc_reg (clock increment & async rst)
│   ├── Program1/                Top-level waveforms for Program 1 (fetch, exec, wb)
│   ├── Program2/                Top-level waveforms for Program 2 (mem, branch, jump)
│   ├── regfile/                 Waveform for tb_regfile (falling-edge write, dual read)
│   ├── signext/                 Waveform for tb_signext (sign vs zero extension)
│   └── sl2/                     Waveform for tb_sl2
│
├── report/                      Technical report and verification documentation
│   ├── report.pdf               Complete submission-ready technical report (31 pages)
│   ├── report.html              Print-styled HTML source used for PDF compilation
│   ├── architecture_diagram.svg Custom high-resolution vector architectural diagram
│   ├── build_report.py          Automated build script for HTML & PDF compilation
│   ├── tb_mips_program1.txt     Verbatim console simulation log for Program 1
│   └── tb_mips_program2.txt     Verbatim console simulation log for Program 2
│
├── README.txt                   This file (Setup, execution, and verification guide)
└── README.md                    Quick-start markdown summary


================================================================================
2. CONFIGURATION OF $readmemh PATHS (DIR PARAMETER)
================================================================================

The instruction memory (`src/imem.v`) loads hex machine code files via Verilog's
`$readmemh` system task. To ensure compatibility across different operating systems
and file locations, file paths are parameterized in `tb/tb_imem.v` and `tb/tb_mips.v`.

IMPORTANT PATH RULES:
1. Verilog requires FORWARD SLASHES (`/`) in file path strings, even on Microsoft
   Windows (e.g., use `C:/Users/.../programs/` and NOT `C:\Users\...\programs\`).
2. The path parameter `DIR` must terminate with a trailing forward slash (`/`).

Current Path Configuration in `tb/tb_mips.v`:
--------------------------------------------
```verilog
parameter DIR = "C:/Users/monae/OneDrive/Desktop/MIPS-architecture-main/MIPS-architecture-main/programs/";
```

If moving the project to a different machine (e.g., Person B's laptop):
- Open `tb/tb_mips.v` and `tb/tb_imem.v`.
- Update line 15 with your local path:
  `parameter DIR = "C:/your/path/to/repository/programs/";`
  or use a relative path if supported by your simulator working directory:
  `parameter DIR = "../programs/";`


================================================================================
3. PROGRAM SELECTION IN tb_mips.v
================================================================================

`tb/tb_mips.v` supports selecting between Test Program 1 and Test Program 2 via:
1. Parameter default in line 16:
   `parameter PROG = "program1";`  (or `"program2"`)
2. Verilog Preprocessor Macro (`PROG2`):
   ```verilog
   `ifdef PROG2
       mips #(.FILE({DIR, "program2.hex"})) dut (.clk(clk), .reset(reset));
   `else
       mips #(.FILE({DIR, PROG, ".hex"})) dut (.clk(clk), .reset(reset));
   `endif
   ```
   This allows seamless CLI selection without modifying source code:
   - For Program 1: compile `tb_mips.v` normally.
   - For Program 2: pass `-d PROG2` to `xvlog`.


================================================================================
4. HOW TO RUN SIMULATIONS IN VIVADO GUI
================================================================================

To run simulations in the AMD Vivado GUI:

1. Open the Vivado project:
   - Open Vivado (2020.1 or newer; tested on Vivado 2025.2).
   - Click "Open Project" and select:
     `C:\AMDDesignTools\Projects\MIPS\MIPS.xpr`
     (or create a new RTL project and add `src/*.v` and `tb/*.v`).

2. Running any leaf testbench (e.g., `tb_alu`, `tb_regfile`, `tb_if_id`, etc.):
   - In the "Sources" window, expand "Simulation Sources" -> "sim_1".
   - Right-click the desired testbench (e.g., `tb_alu.v`) and select "Set as Top".
   - In the "Flow Navigator" panel on the left, click "Run Simulation" -> "Run Behavioral Simulation".
   - The simulation will automatically run until `$finish;` is executed.
   - Check the Vivado "Tcl Console":
     You will observe: `PASS tb_<module>` with 0 errors.
   - Click "Zoom Fit" (or press Ctrl+Shift+F) in the waveform window to view all signal transitions.

3. Running Top-Level Testbench `tb_mips`:
   - Right-click `tb_mips.v` in Simulation Sources and select "Set as Top".
   - Under Simulation Settings:
     - To run Program 1: Keep default settings.
     - To run Program 2: In "Simulation Settings" -> "Compilation", add `-d PROG2`
       to "more options", or change line 16 of `tb_mips.v` to `parameter PROG = "program2";`.
   - Click "Run Behavioral Simulation".
   - Console will display final register state and confirm PASS.


================================================================================
5. HOW TO RUN SIMULATIONS VIA VIVADO CLI (BATCH MODE)
================================================================================

You can run automated, headless simulations from PowerShell / Command Prompt
using AMD Vivado's CLI executables (`xvlog`, `xelab`, `xsim`):

Setup Vivado CLI in PowerShell:
```powershell
$env:PATH = "C:\AMDDesignTools\2025.2\Vivado\bin;" + $env:PATH
```

A. Run any leaf testbench (e.g., `tb_alu`):
```powershell
xvlog C:\Users\monae\OneDrive\Desktop\MIPS-architecture-main\MIPS-architecture-main\src\alu.v C:\Users\monae\OneDrive\Desktop\MIPS-architecture-main\MIPS-architecture-main\tb\tb_alu.v
xelab tb_alu -s top_sim
xsim top_sim -R
```

B. Run top-level processor on Program 1:
```powershell
xvlog (Get-ChildItem "C:\Users\monae\OneDrive\Desktop\MIPS-architecture-main\MIPS-architecture-main\src\*.v" | Select-Object -ExpandProperty FullName) C:\Users\monae\OneDrive\Desktop\MIPS-architecture-main\MIPS-architecture-main\tb\tb_mips.v
xelab tb_mips -s top_sim
xsim top_sim -R
```

C. Run top-level processor on Program 2 (with -d PROG2):
```powershell
xvlog -d PROG2 (Get-ChildItem "C:\Users\monae\OneDrive\Desktop\MIPS-architecture-main\MIPS-architecture-main\src\*.v" | Select-Object -ExpandProperty FullName) C:\Users\monae\OneDrive\Desktop\MIPS-architecture-main\MIPS-architecture-main\tb\tb_mips.v
xelab tb_mips -s top_sim
xsim top_sim -R
```


================================================================================
6. MARS SIMULATOR SETUP & HEX GENERATION
================================================================================

Machine code files (`programs/program1.hex` and `programs/program2.hex`) were
assembled and validated using the MARS MIPS Simulator:

1. Memory Configuration:
   - In MARS, open Settings -> Memory Configuration.
   - Select: "Compact, Text at Address 0".
   - This ensures program instructions start at address `0x00000000` (matching
     our hardware `pc_reg` reset address) and data memory starts at `0x00000000`.

2. Assembling and Exporting Hex:
   - Open `programs/program1.asm` (or `program2.asm`).
   - Click "Assemble" (F3).
   - In the menu, select File -> Dump Memory.
   - Choose Memory Segment: `.text (0x00000000 - ...)`
   - Choose Dump Format: "Hexadecimal Text"
   - Save directly as `programs/program1.hex` (or `program2.hex`).


================================================================================
7. SELF-CHECKING VERIFICATION STATUS (100% PASS)
================================================================================

All 18 modules have been thoroughly verified with strict self-checking testbenches:

 #   Testbench           Target Module      Status   Coverage Highlights
--------------------------------------------------------------------------------
 1   tb_adder            adder.v            PASS     Normal, wrap-around, large adds
 2   tb_alu              alu.v              PASS     All 9 operations, Zero flag, SRA
 3   tb_alu_dec          alu_dec.v          PASS     Fixed ALUOps, 9 Functs, default
 4   tb_control_unit     control_unit.v     PASS     All 17 instrs + nop + unknown op
 5   tb_dmem             dmem.v             PASS     Posedge write, WE=0, boundary A=252
 6   tb_ex_mem           ex_mem.v           PASS     Reset, posedge capture, control bits
 7   tb_id_ex            id_ex.v            PASS     Reset, 13 outputs, 1-bit isolation
 8   tb_if_id            if_id.v            PASS     T=0 init, posedge capture, mid reset
 9   tb_imem             imem.v             PASS     Hex load, word align, unaligned A
10   tb_main_dec         main_dec.v         PASS     All 9 opcodes + unknown opcode
11   tb_mem_wb           mem_wb.v           PASS     Reset, 5 outputs, pattern tests
12   tb_mux2             mux2.v             PASS     32-bit and 5-bit width tests
13   tb_pc_reg           pc_reg.v           PASS     Sync increment, hold, async reset
14   tb_regfile          regfile.v          PASS     Falling edge write, $zero invariant
15   tb_signext          signext.v          PASS     Sign extend vs. zero extend
16   tb_sl2              sl2.v              PASS     Shift left by 2, zero padding
17   tb_datapath         datapath.v         PASS     Multi-stage pipeline integration
18a  tb_mips (prog1)     mips.v             PASS     Full execution, arithmetic/logic
18b  tb_mips (prog2)     mips.v             PASS     Full execution, memory/branch/jump
--------------------------------------------------------------------------------
OVERALL VERIFICATION RESULT: 18 / 18 TESTBENCHES PASS (0 ERRORS)
================================================================================
