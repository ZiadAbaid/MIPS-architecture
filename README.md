# ELCT707 Milestone 2 — Pipelined MIPS32 Processor (Hazard Unit + MAC)

5-stage pipelined MIPS32 processor in Verilog HDL with full hardware hazard handling (data forwarding, load-use stalling, early branch resolution in ID) and a parallel EX-stage Multiply-Accumulate (`mac`) unit for 1-D convolution.

## Team
- **Amr Ahmed Mohamed Elmadawy** (`61-10320`, T-05)
- **Ziad Ahmed** (`61-36390`, T-05)

## Repository Layout
- `src/` — 20 RTL Verilog modules (`hazard_unit.v`, `mux3.v`, `mac_unit.v`, updated pipeline registers, `main_dec.v`, `control_unit.v`, `dmem.v`, `datapath.v`, `mips.v`, etc.)
- `tb/` — 21 self-checking Verilog testbenches (including `tb_hazard_unit.v`, `tb_mac_unit.v`, `tb_mux3.v`, and `tb_mips.v` with cycle/stall/flush/CPI counters)
- `programs/` — `hazards.asm` / `.hex`, `conv.asm` / `.hex`, `conv_data.hex`, plus Milestone 1 regression programs `program1.*` and `program2.*`
- `waves/m2/` — 20 Vivado 2025.2 GUI waveform screenshots + `waves/m2_mips.wcfg`
- `report/` — `report.pdf`, vector SVG diagrams (`architecture_m2_diagram.svg`, `ex_stage_mac_diagram.svg`), and verbatim `tb_mips` logs (`tb_mips_hazards.txt`, `tb_mips_conv.txt`)

## Quick Start (Vivado CLI)
Update `localparam DIR` in `tb/tb_mips.v`, `tb/tb_imem.v`, and `tb/tb_dmem.v` to point to your local `programs/` directory (forward slashes, trailing `/`), then run:

```powershell
$env:PATH = "C:\AMDDesignTools\2025.2\Vivado\bin;" + $env:PATH
xvlog -d PROG_HAZARDS (Get-ChildItem src/*.v | Select -Expand FullName) tb/tb_mips.v
xelab tb_mips -s sim_hazards; xsim sim_hazards -R

xvlog -d PROG_CONV (Get-ChildItem src/*.v | Select -Expand FullName) tb/tb_mips.v
xelab tb_mips -s sim_conv; xsim sim_conv -R
```

See [README.txt](README.txt) for all 21 testbenches and Vivado GUI instructions.
