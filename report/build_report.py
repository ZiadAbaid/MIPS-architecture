import os
import subprocess
import urllib.parse

REPO_DIR = r"C:\Users\monae\OneDrive\Desktop\MIPS-architecture-main\MIPS-architecture-main"
REPORT_DIR = os.path.join(REPO_DIR, "report")
WAVES_DIR = os.path.join(REPO_DIR, "waves")

import base64

def get_base64_img(subfolder, filename):
    p = os.path.join(WAVES_DIR, subfolder, filename)
    with open(p, "rb") as f:
        data = f.read()
    b64 = base64.b64encode(data).decode("ascii")
    return f"data:image/png;base64,{b64}"

waves = {
    'if_id': get_base64_img('if_id', 'Screenshot 2026-11-22 211912.png'),
    'id_ex': get_base64_img('id_ex', 'Screenshot 2026-11-22 223919.png'),
    'ex_mem': get_base64_img('ex_mem', 'Screenshot 2026-11-22 222220.png'),
    'mem_wb': get_base64_img('mem_wb', 'Screenshot 2026-11-22 225316.png'),
    'regfile': get_base64_img('regfile', 'Screenshot 2026-11-22 231004.png'),
    'alu': get_base64_img('alu', 'Screenshot 2026-11-22 213823.png'),
    'main_dec': get_base64_img('main_dec', 'Screenshot 2026-11-22 225121.png'),
    'alu_dec': get_base64_img('alu_dec', 'Screenshot 2026-11-22 220840.png'),
    'control_unit': get_base64_img('control_unit', 'Screenshot 2026-11-22 221112.png'),
    'dmem_write': get_base64_img('dmem', 'Screenshot 2026-11-22 221740.png'),
    'dmem_protect': get_base64_img('dmem', 'Screenshot 2026-11-22 221806.png'),
    'dmem_read': get_base64_img('dmem', 'Screenshot 2026-11-22 221832.png'),
    'imem': get_base64_img('imem', 'Screenshot 2026-11-22 224339.png'),
    'signext': get_base64_img('signext', 'Screenshot 2026-11-22 232730.png'),
    'pc_reg_run': get_base64_img('pc_reg', 'Screenshot 2026-11-22 213402.png'),
    'pc_reg_reset': get_base64_img('pc_reg', 'Screenshot 2026-11-22 213424.png'),
    'adder': get_base64_img('adder', 'Screenshot 2026-11-22 212456.png'),
    'mux2': get_base64_img('mux2', 'Screenshot 2026-11-22 230151.png'),
    'sl2': get_base64_img('sl2', 'Screenshot 2026-11-22 232921.png'),
    'datapath': get_base64_img('datapath', 'Screenshot 2026-11-22 233132.png'),
    'p1_fetch': get_base64_img('Program1', 'Screenshot 2026-11-22 195011.png'),
    'p1_exec': get_base64_img('Program1', 'Screenshot 2026-11-22 195045.png'),
    'p1_wb': get_base64_img('Program1', 'Screenshot 2026-11-22 195114.png'),
    'p2_w1': get_base64_img('Program2', 'Screenshot 2026-11-22 193118.png'),
    'p2_w2': get_base64_img('Program2', 'Screenshot 2026-11-22 193203.png'),
    'p2_w3': get_base64_img('Program2', 'Screenshot 2026-11-22 193248.png'),
    'p2_w4': get_base64_img('Program2', 'Screenshot 2026-11-22 193320.png'),
    'p2_w5': get_base64_img('Program2', 'Screenshot 2026-11-22 193346.png'),
    'p2_w6': get_base64_img('Program2', 'Screenshot 2026-11-22 193526.png'),
    'p2_w7': get_base64_img('Program2', 'Screenshot 2026-11-22 194010.png')
}

# Read console logs
with open(os.path.join(REPORT_DIR, "tb_mips_program1.txt"), "r", encoding="utf-8") as f:
    log_p1 = f.read().strip()

with open(os.path.join(REPORT_DIR, "tb_mips_program2.txt"), "r", encoding="utf-8") as f:
    log_p2 = f.read().strip()

# Read SVG diagram
with open(os.path.join(REPORT_DIR, "architecture_diagram.svg"), "r", encoding="utf-8") as f:
    svg_diagram = f.read().strip()

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>ELCT707 Milestone 1 Technical Report - 5-Stage Pipelined MIPS32 Processor</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 16mm 14mm 16mm 14mm;
    @bottom-right {{
      content: counter(page);
      font-size: 8.5pt;
      font-family: 'Segoe UI', Arial, sans-serif;
      color: #64748b;
    }}
    @bottom-left {{
      content: "ELCT707 Microcomputer Applications — Milestone 1 Report";
      font-size: 8.5pt;
      font-family: 'Segoe UI', Arial, sans-serif;
      color: #64748b;
    }}
  }}

  *, *:before, *:after {{
    box-sizing: border-box;
  }}

  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    font-size: 9.5pt;
    line-height: 1.45;
    color: #1e293b;
    background-color: #ffffff;
    margin: 0;
    padding: 0;
  }}

  /* Page break utilities */
  .page-break {{
    page-break-after: always;
    break-after: page;
  }}

  .avoid-break {{
    break-inside: avoid;
    page-break-inside: avoid;
  }}

  /* Cover Page */
  .cover-page {{
    height: 100vh;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 20mm 10mm 15mm 10mm;
    text-align: center;
  }}

  .cover-header {{
    border-bottom: 2px solid #0f172a;
    padding-bottom: 15px;
  }}

  .cover-univ {{
    font-size: 14pt;
    font-weight: 700;
    color: #0f172a;
    letter-spacing: 0.5px;
    margin: 0;
    text-transform: uppercase;
  }}

  .cover-faculty {{
    font-size: 11pt;
    font-weight: 600;
    color: #334155;
    margin: 4px 0 0 0;
  }}

  .cover-course {{
    font-size: 10.5pt;
    color: #64748b;
    margin: 4px 0 0 0;
  }}

  .cover-body {{
    margin: 40px 0;
  }}

  .cover-title {{
    font-size: 24pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.25;
    margin: 0 0 10px 0;
  }}

  .cover-subtitle {{
    font-size: 13pt;
    font-weight: 500;
    color: #2563eb;
    margin: 0 0 25px 0;
  }}

  .cover-badge {{
    display: inline-block;
    background: #f1f5f9;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 6px 16px;
    font-size: 10pt;
    font-weight: 600;
    color: #0f172a;
  }}

  .cover-meta-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 20px;
    margin-top: 30px;
    text-align: left;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 18px 24px;
  }}

  .meta-title {{
    font-size: 9pt;
    font-weight: 700;
    color: #64748b;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 8px;
  }}

  .meta-item {{
    font-size: 10pt;
    color: #0f172a;
    margin-bottom: 6px;
  }}

  .meta-item strong {{
    color: #0f172a;
  }}

  .placeholder-callout {{
    color: #dc2626;
    background: #fef2f2;
    border: 1px dashed #f87171;
    padding: 2px 6px;
    border-radius: 4px;
    font-weight: 600;
  }}

  .cover-footer {{
    border-top: 1px solid #e2e8f0;
    padding-top: 12px;
    font-size: 9.5pt;
    color: #64748b;
  }}

  /* Typography */
  h1 {{
    font-size: 16pt;
    font-weight: 700;
    color: #0f172a;
    border-bottom: 1.5px solid #2563eb;
    padding-bottom: 4px;
    margin: 22px 0 12px 0;
  }}

  h2 {{
    font-size: 12.5pt;
    font-weight: 700;
    color: #1e293b;
    margin: 16px 0 8px 0;
  }}

  h3 {{
    font-size: 10.5pt;
    font-weight: 600;
    color: #334155;
    margin: 12px 0 6px 0;
  }}

  p {{
    margin: 0 0 8px 0;
    text-align: justify;
  }}

  ul, ol {{
    margin: 0 0 10px 0;
    padding-left: 20px;
  }}

  li {{
    margin-bottom: 3px;
  }}

  /* Tables */
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 10px 0 14px 0;
    font-size: 8pt;
  }}

  thead {{
    display: table-header-group;
  }}

  tr {{
    page-break-inside: avoid;
    break-inside: avoid;
  }}

  th, td {{
    border: 1px solid #cbd5e1;
    padding: 5px 7px;
    text-align: left;
    vertical-align: middle;
  }}

  th {{
    background-color: #f1f5f9;
    color: #0f172a;
    font-weight: 700;
  }}

  tr:nth-child(even) td {{
    background-color: #f8fafc;
  }}

  .table-compact th, .table-compact td {{
    padding: 3.5px 5px;
    font-size: 7.5pt;
  }}

  .cell-mono {{
    font-family: Consolas, monospace;
    font-size: 8pt;
  }}

  .cell-center {{
    text-align: center;
  }}

  .cell-pass {{
    font-weight: 700;
    color: #16a34a;
    text-align: center;
  }}

  .highlight-row {{
    background-color: #fef3c7 !important;
  }}

  /* Code blocks & Pre */
  pre, code {{
    font-family: Consolas, "Courier New", monospace;
  }}

  pre {{
    background: #f8fafc;
    color: #0f172a;
    padding: 8px 12px;
    border-radius: 5px;
    font-size: 7.5pt;
    line-height: 1.35;
    overflow-x: auto;
    margin: 6px 0 10px 0;
    border: 1px solid #cbd5e1;
    border-left: 3.5px solid #2563eb;
  }}

  p code, td code, li code {{
    background: #f1f5f9;
    color: #0f172a;
    padding: 1px 4px;
    border-radius: 3px;
    font-size: 8pt;
    border: 1px solid #cbd5e1;
  }}

  .console-box {{
    background: #f8fafc;
    color: #0f172a;
    border: 1px solid #cbd5e1;
    border-left: 3.5px solid #16a34a;
    border-radius: 6px;
    padding: 8px 12px;
    font-family: Consolas, monospace;
    font-size: 7.5pt;
    line-height: 1.35;
    margin: 8px 0;
  }}

  /* Figures */
  .figure {{
    margin: 10px 0 14px 0;
    text-align: center;
    page-break-inside: avoid;
    break-inside: avoid;
  }}

  .figure img {{
    max-width: 100%;
    height: auto;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06);
    display: block;
    margin: 0 auto;
  }}

  .figure-caption {{
    font-size: 8pt;
    color: #475569;
    margin-top: 4px;
    text-align: center;
  }}

  .figure-caption strong {{
    color: #0f172a;
  }}

  /* Callout notes */
  .callout {{
    background: #eff6ff;
    border-left: 3.5px solid #2563eb;
    padding: 8px 12px;
    margin: 8px 0;
    border-radius: 0 5px 5px 0;
    font-size: 8.5pt;
  }}

  .callout-amber {{
    background: #fffbeb;
    border-left: 3.5px solid #d97706;
  }}

  .callout-title {{
    font-weight: 700;
    margin-bottom: 2px;
    color: #0f172a;
  }}
</style>
</head>
<body>

<!-- ==================== SECTION 1: COVER PAGE ==================== -->
<div class="cover-page page-break">
  <div class="cover-header">
    <div class="cover-univ">German University in Cairo (GUC)</div>
    <div class="cover-faculty">Faculty of Information Engineering and Technology</div>
    <div class="cover-course">Department of Computer Science &amp; Engineering • ELCT707 Microcomputer Applications</div>
  </div>

  <div class="cover-body">
    <div class="cover-badge">Milestone 1 Deliverable Report</div>
    <div class="cover-title" style="margin-top: 15px;">5-Stage Pipelined MIPS32 Processor</div>
    <div class="cover-subtitle">Design, Datapath &amp; Control Implementation, Hazard-Free Verification &amp; Simulation Analysis</div>

    <div class="cover-meta-grid">
      <div>
        <div class="meta-title">Instructional Team</div>
        <div class="meta-item"><strong>Lecturer:</strong> Dr. Sarah Azzam</div>
        <div class="meta-item"><strong>Teaching Assistant:</strong> Eng. Mostafa Elshimy</div>
        <div class="meta-item" style="margin-top: 10px;"><strong>Course Code:</strong> ELCT707</div>
        <div class="meta-item"><strong>Semester:</strong> Winter / Fall 2026</div>
      </div>
      <div>
        <div class="meta-title">Student Design Team</div>
        <div class="meta-item"><strong>Member 1:</strong> Amr Ahmed Mohamed Elmadawy</div>
        <div class="meta-item"><strong>Student ID:</strong> 61-10320 (Tutorial T-05)</div>
        <div class="meta-item" style="margin-top: 8px;"><strong>Member 2:</strong> Ziad Ahmed</div>
        <div class="meta-item"><strong>Student ID:</strong> 61-36390 (Tutorial T-05)</div>
      </div>
    </div>
  </div>

  <div class="cover-footer">
    <div><strong>Submission Date:</strong> 23 November 2026 • Cairo, Egypt</div>
    <div style="font-size: 8pt; margin-top: 3px;">Repository: Milestone 1 Pipelined MIPS32 HDL • Fully Functional &amp; Self-Checking Verified</div>
  </div>
</div>

<!-- ==================== SECTION 2: SYSTEM ARCHITECTURE ==================== -->
<h1>2. System Architecture &amp; Pipeline Stages</h1>

<p>
This project presents the complete hardware implementation of a 5-stage pipelined MIPS-like 32-bit processor in Verilog HDL.
The architecture implements the classic RISC pipeline: <strong>Instruction Fetch (IF)</strong>, <strong>Instruction Decode (ID)</strong>, <strong>Execute (EX)</strong>, <strong>Memory Access (MEM)</strong>, and <strong>Writeback (WB)</strong>.
In Milestone 1, there is no dynamic hazard forwarding or stalling unit; software avoids data and control hazards through strict spacing rules (insertion of independent instructions or <code>nop</code>s).
</p>

<h2>2.1 Complete Architectural Diagram</h2>
<p>
Figure 2.1 illustrates the structural interconnect of all 18 RTL modules, their stage-by-stage data paths, and control signal propagation. The four required architectural enhancements over the base textbook architecture are prominently highlighted.
</p>

<div class="figure avoid-break">
  {svg_diagram}
  <div class="figure-caption">
    <strong>Figure 2.1:</strong> Complete 5-Stage Pipelined MIPS32 Architecture Diagram with Pipeline Registers and Milestone 1 Additions (Highlighted in Amber).
  </div>
</div>

<h2>2.2 Milestone 1 Architectural Additions</h2>
<p>
The base architecture has been augmented with four essential additions to satisfy the project ISA specification:
</p>

<ol>
  <li>
    <strong>4-bit ALU Control (<code>ALUControl[3:0]</code>):</strong>
    The standard architecture utilizes a 3-bit control field supporting up to 8 operations. To support all 9 required ALU operations (including arithmetic right shift <code>sra</code>, logical right shift <code>srl</code>, and <code>nor</code>), the bus width was expanded to 4 bits across the ALU decoder (<code>alu_dec.v</code>), control unit (<code>control_unit.v</code>), pipeline registers (<code>id_ex.v</code>), and the ALU core (<code>alu.v</code>).
  </li>
  <li>
    <strong>Shift Amount Routing (<code>shamt = SignImmE[10:6]</code>):</strong>
    MIPS R-type shift instructions (<code>sll</code>, <code>srl</code>, <code>sra</code>) specify their 5-bit constant shift distance in instruction bits <code>[10:6]</code>. Rather than allocating a dedicated pipeline register field, the datapath taps <code>shamt = SignImmE[10:6]</code> directly from the existing immediate bus in the EX stage. During shifts, the target register <code>rt</code> is shifted through operand <code>SrcBE</code> with <code>ALUSrcE = 0</code>.
  </li>
  <li>
    <strong>Zero-Extension for Bitwise Immediates (<code>ZeroExtD</code>):</strong>
    While memory (<code>lw</code>, <code>sw</code>) and arithmetic (<code>addi</code>) immediates require 16-to-32-bit sign extension, bitwise logical immediate instructions (<code>andi</code>, <code>ori</code>, <code>xori</code>) require zero extension to avoid corrupting upper register bits. A dedicated <code>ZeroExtD</code> control output was added to the main decoder and routed to the extension unit (<code>signext.v</code>), driving <code>y = zeroext ? {{16'b0, a}} : {{{{16{{a[15]}}}}, a}}</code>.
  </li>
  <li>
    <strong>Dedicated Jump Logic (<code>JumpD</code> &amp; <code>PCJumpD</code>):</strong>
    Unconditional jump (<code>j</code>) is resolved early in the ID stage. The 26-bit target field is left-shifted by 2 and concatenated with the upper 4 bits of the incremented PC: <code>PCJumpD = {{PCPlus4D[31:28], InstrD[25:0], 2'b00}}</code>. The Next-PC selection multiplexer in the IF stage enforces strict priority:
    <code>JumpD ? PCJumpD : (PCSrcM ? PCBranchM : PCPlus4F)</code>.
  </li>
</ol>

<h2>2.3 Stage-by-Stage Functional Breakdown</h2>
<ul>
  <li>
    <strong>Instruction Fetch (IF):</strong>
    The 32-bit program counter register (<code>pc_reg</code>) holds the current fetch address <code>PCF</code>, initialized to <code>32'h00000000</code> upon asynchronous reset. The instruction memory (<code>imem</code>) performs an asynchronous combinational read using word address <code>PCF[7:2]</code> to produce <code>InstrF</code>. Concurrently, a dedicated 32-bit adder (<code>adder</code>) calculates the sequential address <code>PCPlus4F = PCF + 4</code>.
  </li>
  <li>
    <strong>Instruction Decode (ID):</strong>
    The fetched instruction is buffered into <code>InstrD</code> by the <code>if_id</code> register. The control unit (<code>control_unit</code>) inspects opcode <code>OpD = InstrD[31:26]</code> and function <code>FunctD = InstrD[5:0]</code> to generate all synchronous control signals. The dual-port register file (<code>regfile</code>) reads source registers <code>rs = InstrD[25:21]</code> on port <code>RD1</code> and <code>rt = InstrD[20:16]</code> on port <code>RD2</code> asynchronously. Register <code>$zero</code> is hardwired to 0. The extension unit (<code>signext</code>) computes <code>SignImmD</code>. In this same stage, the WB stage writes its results on the falling clock edge (<code>negedge clk</code>), eliminating half-cycle read-after-write hazards between WB and ID.
  </li>
  <li>
    <strong>Execute (EX):</strong>
    Operands and control vectors are captured into the <code>id_ex</code> register on the rising clock edge. <code>SrcAE</code> takes <code>RD1E</code>. A 2-to-1 multiplexer (<code>mux2</code>) driven by <code>ALUSrcE</code> selects between <code>RD2E</code> (for R-type instructions) and <code>SignImmE</code> (for I-type memory/arithmetic) to form <code>SrcBE</code>. The ALU computes the 32-bit result <code>ALUOutE</code> and asserts <code>ZeroE</code> if the result is all zeros. A second adder calculates the branch target address <code>PCBranchE = (SignImmE &lt;&lt; 2) + PCPlus4E</code>. A 5-bit multiplexer driven by <code>RegDstE</code> selects the destination register index <code>WriteRegE</code> between <code>RtE</code> and <code>RdE</code>.
  </li>
  <li>
    <strong>Memory Access (MEM):</strong>
    The <code>ex_mem</code> register captures execution results. <code>ALUOutM</code> supplies the memory address to the data memory (<code>dmem</code>), while <code>WriteDataM</code> provides the store data. Stores occur synchronously on <code>posedge clk</code> when <code>MemWriteM = 1</code>; loads perform combinational word reads at <code>ALUOutM[7:2]</code>. The branch decision is resolved here: an AND gate computes <code>PCSrcM = BranchM &amp; ZeroM</code>, redirecting the Next-PC mux in the IF stage if a branch condition evaluates true.
  </li>
  <li>
    <strong>Writeback (WB):</strong>
    The <code>mem_wb</code> register transfers memory/ALU results to the final stage. A 32-bit 2-to-1 multiplexer driven by <code>MemtoRegW</code> selects between <code>ALUOutW</code> (computational instructions) and <code>ReadDataW</code> (load instructions) to generate the final writeback bus <code>ResultW</code>. This result is routed back to register file input <code>WD3</code>, addressed by <code>WriteRegW[4:0]</code>, and latched on <code>negedge clk</code> when <code>RegWriteW = 1</code>.
  </li>
</ul>

<h2>2.4 Pipeline Registers Specification</h2>
<p>
All pipeline registers update synchronously on <code>posedge clk</code> and clear to zero immediately upon active-high asynchronous <code>reset</code>. A cleared control word injects a harmless bubble (nop equivalent). Table 2.1 documents the exact signal partition across all pipeline stages.
</p>

<table class="avoid-break">
  <thead>
    <tr>
      <th>Register Module</th>
      <th>Clock / Reset</th>
      <th>Buffered Data Signals (Bits)</th>
      <th>Buffered Control Signals (Bits)</th>
      <th>Verilog File</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>IF / ID</strong></td>
      <td><code>posedge clk</code><br>Async Active-High <code>reset</code></td>
      <td><code>InstrD [31:0]</code><br><code>PCPlus4D [31:0]</code></td>
      <td><em>None (Control decoded in ID)</em></td>
      <td><code>src/if_id.v</code></td>
    </tr>
    <tr>
      <td><strong>ID / EX</strong></td>
      <td><code>posedge clk</code><br>Async Active-High <code>reset</code></td>
      <td><code>RD1E [31:0]</code>, <code>RD2E [31:0]</code><br><code>SignImmE [31:0]</code>, <code>PCPlus4E [31:0]</code><br><code>RtE [4:0]</code>, <code>RdE [4:0]</code></td>
      <td><code>RegWriteE</code>, <code>MemtoRegE</code>, <code>MemWriteE</code>, <code>BranchE</code><br><code>ALUControlE [3:0]</code>, <code>ALUSrcE</code>, <code>RegDstE</code></td>
      <td><code>src/id_ex.v</code></td>
    </tr>
    <tr>
      <td><strong>EX / MEM</strong></td>
      <td><code>posedge clk</code><br>Async Active-High <code>reset</code></td>
      <td><code>ALUOutM [31:0]</code>, <code>WriteDataM [31:0]</code><br><code>PCBranchM [31:0]</code>, <code>WriteRegM [4:0]</code><br><code>ZeroM [1 bit]</code></td>
      <td><code>RegWriteM</code>, <code>MemtoRegM</code>, <code>MemWriteM</code>, <code>BranchM</code></td>
      <td><code>src/ex_mem.v</code></td>
    </tr>
    <tr>
      <td><strong>MEM / WB</strong></td>
      <td><code>posedge clk</code><br>Async Active-High <code>reset</code></td>
      <td><code>ALUOutW [31:0]</code>, <code>ReadDataW [31:0]</code><br><code>WriteRegW [4:0]</code></td>
      <td><code>RegWriteW</code>, <code>MemtoRegW</code></td>
      <td><code>src/mem_wb.v</code></td>
    </tr>
  </tbody>
</table>

<!-- ==================== SECTION 3: MODULE INVENTORY ==================== -->
<h1>3. Module Inventory Table</h1>
<p>
The complete design consists of exactly 18 Verilog RTL source files in <code>src/</code>. Every block is an independent, modular entity with fully standardized port naming matching the project contract. Table 3.1 details the exact ports, bit widths, and functionality of all modules.
</p>

<table class="table-compact">
  <thead>
    <tr>
      <th>#</th>
      <th>Module &amp; File</th>
      <th>Input Ports (Width)</th>
      <th>Output Ports (Width)</th>
      <th>Functional Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <td><code>adder</code><br><code>src/adder.v</code></td>
      <td><code>a [31:0]</code>, <code>b [31:0]</code></td>
      <td><code>y [31:0]</code></td>
      <td>Combinational 32-bit adder (<code>y = a + b</code>) used for PC+4 and branch target computation.</td>
    </tr>
    <tr>
      <td>2</td>
      <td><code>alu</code><br><code>src/alu.v</code></td>
      <td><code>SrcA [31:0]</code>, <code>SrcB [31:0]</code><br><code>ALUControl [3:0]</code>, <code>shamt [4:0]</code></td>
      <td><code>ALUOut [31:0]</code><br><code>Zero [1 bit]</code></td>
      <td>32-bit ALU supporting 9 operations (add, sub, and, or, xor, nor, sll, srl, sra) with Zero flag.</td>
    </tr>
    <tr>
      <td>3</td>
      <td><code>alu_dec</code><br><code>src/alu_dec.v</code></td>
      <td><code>ALUOp [2:0]</code>, <code>Funct [5:0]</code></td>
      <td><code>ALUControl [3:0]</code></td>
      <td>Decodes 3-bit ALUOp and 6-bit Funct into 4-bit ALU control code; defaults to <code>4'b0010</code> (add).</td>
    </tr>
    <tr>
      <td>4</td>
      <td><code>control_unit</code><br><code>src/control_unit.v</code></td>
      <td><code>Op [5:0]</code>, <code>Funct [5:0]</code></td>
      <td><code>RegWriteD</code>, <code>MemtoRegD</code>, <code>MemWriteD</code>, <code>BranchD</code>, <code>ALUControlD [3:0]</code>, <code>ALUSrcD</code>, <code>RegDstD</code>, <code>JumpD</code>, <code>ZeroExtD</code></td>
      <td>Top-level control unit in Decode stage integrating <code>main_dec</code> and <code>alu_dec</code>.</td>
    </tr>
    <tr>
      <td>5</td>
      <td><code>datapath</code><br><code>src/datapath.v</code></td>
      <td><code>clk</code>, <code>reset</code>, <code>RegWriteD</code>, <code>MemtoRegD</code>, <code>MemWriteD</code>, <code>BranchD</code>, <code>ALUControlD [3:0]</code>, <code>ALUSrcD</code>, <code>RegDstD</code>, <code>JumpD</code>, <code>ZeroExtD</code>, <code>InstrF [31:0]</code>, <code>ReadDataM [31:0]</code></td>
      <td><code>OpD [5:0]</code>, <code>FunctD [5:0]</code>, <code>PCF [31:0]</code>, <code>ALUOutM [31:0]</code>, <code>WriteDataM [31:0]</code>, <code>MemWriteM</code></td>
      <td>Pipelined datapath tying together IF, ID, EX, MEM, WB logic and pipeline registers.</td>
    </tr>
    <tr>
      <td>6</td>
      <td><code>dmem</code><br><code>src/dmem.v</code></td>
      <td><code>clk</code>, <code>WE</code>, <code>WD [31:0]</code>, <code>A [31:0]</code></td>
      <td><code>RD [31:0]</code></td>
      <td>64-word data memory; combinational async read (<code>RD = RAM[A[7:2]]</code>), synchronous write on <code>posedge clk</code>.</td>
    </tr>
    <tr>
      <td>7</td>
      <td><code>ex_mem</code><br><code>src/ex_mem.v</code></td>
      <td><code>clk</code>, <code>reset</code>, <code>ALUOutE [31:0]</code>, <code>WriteDataE [31:0]</code>, <code>PCBranchE [31:0]</code>, <code>WriteRegE [4:0]</code>, <code>ZeroE</code>, <code>RegWriteE</code>, <code>MemtoRegE</code>, <code>MemWriteE</code>, <code>BranchE</code></td>
      <td><code>ALUOutM [31:0]</code>, <code>WriteDataM [31:0]</code>, <code>PCBranchM [31:0]</code>, <code>WriteRegM [4:0]</code>, <code>ZeroM</code>, <code>RegWriteM</code>, <code>MemtoRegM</code>, <code>MemWriteM</code>, <code>BranchM</code></td>
      <td>EX/MEM pipeline register buffering ALU results, store data, branch target, write register, and control flags.</td>
    </tr>
    <tr>
      <td>8</td>
      <td><code>id_ex</code><br><code>src/id_ex.v</code></td>
      <td><code>clk</code>, <code>reset</code>, <code>RegWriteD</code>, <code>MemtoRegD</code>, <code>MemWriteD</code>, <code>RD1D [31:0]</code>, <code>RD2D [31:0]</code>, <code>SignImmD [31:0]</code>, <code>PCPlus4D [31:0]</code>, <code>RtD [4:0]</code>, <code>RdD [4:0]</code>, <code>BranchD</code>, <code>ALUControlD [3:0]</code>, <code>ALUSrcD</code>, <code>RegDstD</code></td>
      <td><code>RegWriteE</code>, <code>MemtoRegE</code>, <code>MemWriteE</code>, <code>RD1E [31:0]</code>, <code>RD2E [31:0]</code>, <code>SignImmE [31:0]</code>, <code>PCPlus4E [31:0]</code>, <code>RtE [4:0]</code>, <code>RdE [4:0]</code>, <code>BranchE</code>, <code>ALUControlE [3:0]</code>, <code>ALUSrcE</code>, <code>RegDstE</code></td>
      <td>ID/EX pipeline register holding register data, immediate, PC+4, register addresses, and execution control signals.</td>
    </tr>
    <tr>
      <td>9</td>
      <td><code>if_id</code><br><code>src/if_id.v</code></td>
      <td><code>clk</code>, <code>reset</code>, <code>PCPlus4F [31:0]</code>, <code>InstrF [31:0]</code></td>
      <td><code>InstrD [31:0]</code>, <code>PCPlus4D [31:0]</code></td>
      <td>IF/ID pipeline register buffering fetched instruction and sequential PC+4 with async reset.</td>
    </tr>
    <tr>
      <td>10</td>
      <td><code>imem</code><br><code>src/imem.v</code></td>
      <td><code>A [31:0]</code></td>
      <td><code>RD [31:0]</code></td>
      <td>64-word instruction memory; loaded from hex file via <code>$readmemh</code>; combinational read indexed by <code>A[7:2]</code>.</td>
    </tr>
    <tr>
      <td>11</td>
      <td><code>main_dec</code><br><code>src/main_dec.v</code></td>
      <td><code>Op [5:0]</code></td>
      <td><code>RegWrite</code>, <code>MemtoReg</code>, <code>MemWrite</code>, <code>Branch</code>, <code>ALUOp [2:0]</code>, <code>ALUSrc</code>, <code>RegDst</code>, <code>Jump</code>, <code>ZeroExt</code></td>
      <td>Combinational main decoder translating 6-bit opcode into high-level datapath control signals.</td>
    </tr>
    <tr>
      <td>12</td>
      <td><code>mem_wb</code><br><code>src/mem_wb.v</code></td>
      <td><code>clk</code>, <code>reset</code>, <code>ReadDataM [31:0]</code>, <code>ALUOutM [31:0]</code>, <code>WriteRegM [4:0]</code>, <code>RegWriteM</code>, <code>MemtoRegM</code></td>
      <td><code>ReadDataW [31:0]</code>, <code>ALUOutW [31:0]</code>, <code>WriteRegW [4:0]</code>, <code>RegWriteW</code>, <code>MemtoRegW</code></td>
      <td>MEM/WB pipeline register buffering memory data, ALU result, destination register, and writeback enables.</td>
    </tr>
    <tr>
      <td>13</td>
      <td><code>mips</code><br><code>src/mips.v</code></td>
      <td><code>clk</code>, <code>reset</code></td>
      <td><em>None (Top-Level SoC)</em></td>
      <td>Top-level processor module instantiating <code>imem</code>, <code>dmem</code>, <code>control_unit</code>, and <code>datapath</code>.</td>
    </tr>
    <tr>
      <td>14</td>
      <td><code>mux2</code><br><code>src/mux2.v</code></td>
      <td><code>d0 [WIDTH-1:0]</code>, <code>d1 [WIDTH-1:0]</code>, <code>s</code></td>
      <td><code>y [WIDTH-1:0]</code></td>
      <td>Parameterized 2:1 multiplexer (<code>y = s ? d1 : d0</code>); instantiated for 32-bit and 5-bit routing.</td>
    </tr>
    <tr>
      <td>15</td>
      <td><code>pc_reg</code><br><code>src/pc_reg.v</code></td>
      <td><code>clk</code>, <code>reset</code>, <code>PCNextF [31:0]</code></td>
      <td><code>PCF [31:0]</code></td>
      <td>32-bit program counter register with active-high asynchronous reset to 0, updating on <code>posedge clk</code>.</td>
    </tr>
    <tr>
      <td>16</td>
      <td><code>regfile</code><br><code>src/regfile.v</code></td>
      <td><code>clk</code>, <code>A1 [4:0]</code>, <code>A2 [4:0]</code>, <code>A3 [4:0]</code>, <code>WD3 [31:0]</code>, <code>WE3</code></td>
      <td><code>RD1 [31:0]</code>, <code>RD2 [31:0]</code></td>
      <td>32x32 register file with asynchronous dual read ports and synchronous write on falling edge (<code>negedge clk</code>).</td>
    </tr>
    <tr>
      <td>17</td>
      <td><code>signext</code><br><code>src/signext.v</code></td>
      <td><code>a [15:0]</code>, <code>zeroext</code></td>
      <td><code>y [31:0]</code></td>
      <td>Extension unit providing sign extension when <code>zeroext=0</code> or zero extension when <code>zeroext=1</code>.</td>
    </tr>
    <tr>
      <td>18</td>
      <td><code>sl2</code><br><code>src/sl2.v</code></td>
      <td><code>a [31:0]</code></td>
      <td><code>y [31:0]</code></td>
      <td>Shift-left-by-2 combinational module (<code>y = {{a[29:0], 2'b00}}</code>) for word-aligning branch offsets.</td>
    </tr>
  </tbody>
</table>

<div class="page-break"></div>

<!-- ==================== SECTION 4: INSTRUCTION SET & CONTROL ==================== -->
<h1>4. Instruction Set &amp; Control Unit Tables</h1>

<h2>4.1 Instruction Formats</h2>
<p>
The processor natively supports 32-bit fixed-length instructions conforming to standard MIPS encoding:
</p>
<ul>
  <li><strong>R-type (Register):</strong> <code>op [31:26]</code> (6 bits) | <code>rs [25:21]</code> (5 bits) | <code>rt [20:16]</code> (5 bits) | <code>rd [15:11]</code> (5 bits) | <code>shamt [10:6]</code> (5 bits) | <code>funct [5:0]</code> (6 bits)</li>
  <li><strong>I-type (Immediate):</strong> <code>op [31:26]</code> (6 bits) | <code>rs [25:21]</code> (5 bits) | <code>rt [20:16]</code> (5 bits) | <code>imm [15:0]</code> (16 bits)</li>
  <li><strong>J-type (Jump):</strong> <code>op [31:26]</code> (6 bits) | <code>target [25:0]</code> (26 bits)</li>
</ul>

<h2>4.2 Supported Instruction Set Table</h2>
<p>
The processor implements 17 core instructions (9 R-type, 7 I-type, 1 J-type) plus the official <code>nop</code> pseudo-instruction (encoded as <code>sll $zero, $zero, 0</code> = <code>32'h00000000</code>). Table 4.1 outlines each instruction's syntax, encoding, and formal RTL semantics.
</p>

<table class="table-compact">
  <thead>
    <tr>
      <th>Format</th>
      <th>Instruction</th>
      <th>Syntax</th>
      <th>Opcode</th>
      <th>Funct</th>
      <th>RTL Operation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>R</td>
      <td><code>add</code></td>
      <td><code>add rd, rs, rt</code></td>
      <td><code>000000</code></td>
      <td><code>100000</code></td>
      <td><code>R[rd] &larr; R[rs] + R[rt]</code></td>
    </tr>
    <tr>
      <td>R</td>
      <td><code>sub</code></td>
      <td><code>sub rd, rs, rt</code></td>
      <td><code>000000</code></td>
      <td><code>100010</code></td>
      <td><code>R[rd] &larr; R[rs] - R[rt]</code></td>
    </tr>
    <tr>
      <td>R</td>
      <td><code>and</code></td>
      <td><code>and rd, rs, rt</code></td>
      <td><code>000000</code></td>
      <td><code>100100</code></td>
      <td><code>R[rd] &larr; R[rs] &amp; R[rt]</code></td>
    </tr>
    <tr>
      <td>R</td>
      <td><code>or</code></td>
      <td><code>or rd, rs, rt</code></td>
      <td><code>000000</code></td>
      <td><code>100101</code></td>
      <td><code>R[rd] &larr; R[rs] | R[rt]</code></td>
    </tr>
    <tr>
      <td>R</td>
      <td><code>xor</code></td>
      <td><code>xor rd, rs, rt</code></td>
      <td><code>000000</code></td>
      <td><code>100110</code></td>
      <td><code>R[rd] &larr; R[rs] ^ R[rt]</code></td>
    </tr>
    <tr>
      <td>R</td>
      <td><code>nor</code></td>
      <td><code>nor rd, rs, rt</code></td>
      <td><code>000000</code></td>
      <td><code>100111</code></td>
      <td><code>R[rd] &larr; ~(R[rs] | R[rt])</code></td>
    </tr>
    <tr>
      <td>R</td>
      <td><code>sll</code></td>
      <td><code>sll rd, rt, shamt</code></td>
      <td><code>000000</code></td>
      <td><code>000000</code></td>
      <td><code>R[rd] &larr; R[rt] &lt;&lt; shamt</code></td>
    </tr>
    <tr>
      <td>R</td>
      <td><code>srl</code></td>
      <td><code>srl rd, rt, shamt</code></td>
      <td><code>000000</code></td>
      <td><code>000010</code></td>
      <td><code>R[rd] &larr; R[rt] &gt;&gt; shamt</code> (logical right shift)</td>
    </tr>
    <tr>
      <td>R</td>
      <td><code>sra</code></td>
      <td><code>sra rd, rt, shamt</code></td>
      <td><code>000000</code></td>
      <td><code>000011</code></td>
      <td><code>R[rd] &larr; $signed(R[rt]) &gt;&gt;&gt; shamt</code> (arithmetic right shift)</td>
    </tr>
    <tr>
      <td>I</td>
      <td><code>addi</code></td>
      <td><code>addi rt, rs, imm</code></td>
      <td><code>001000</code></td>
      <td>—</td>
      <td><code>R[rt] &larr; R[rs] + SignExt(imm)</code></td>
    </tr>
    <tr>
      <td>I</td>
      <td><code>andi</code></td>
      <td><code>andi rt, rs, imm</code></td>
      <td><code>001100</code></td>
      <td>—</td>
      <td><code>R[rt] &larr; R[rs] &amp; ZeroExt(imm)</code></td>
    </tr>
    <tr>
      <td>I</td>
      <td><code>ori</code></td>
      <td><code>ori rt, rs, imm</code></td>
      <td><code>001101</code></td>
      <td>—</td>
      <td><code>R[rt] &larr; R[rs] | ZeroExt(imm)</code></td>
    </tr>
    <tr>
      <td>I</td>
      <td><code>xori</code></td>
      <td><code>xori rt, rs, imm</code></td>
      <td><code>001110</code></td>
      <td>—</td>
      <td><code>R[rt] &larr; R[rs] ^ ZeroExt(imm)</code></td>
    </tr>
    <tr>
      <td>I</td>
      <td><code>lw</code></td>
      <td><code>lw rt, imm(rs)</code></td>
      <td><code>100011</code></td>
      <td>—</td>
      <td><code>R[rt] &larr; Mem[R[rs] + SignExt(imm)]</code></td>
    </tr>
    <tr>
      <td>I</td>
      <td><code>sw</code></td>
      <td><code>sw rt, imm(rs)</code></td>
      <td><code>101011</code></td>
      <td>—</td>
      <td><code>Mem[R[rs] + SignExt(imm)] &larr; R[rt]</code></td>
    </tr>
    <tr>
      <td>I</td>
      <td><code>beq</code></td>
      <td><code>beq rs, rt, label</code></td>
      <td><code>000100</code></td>
      <td>—</td>
      <td><code>if (R[rs] == R[rt]) PC &larr; PC + 4 + (SignExt(imm) &lt;&lt; 2)</code></td>
    </tr>
    <tr>
      <td>J</td>
      <td><code>j</code></td>
      <td><code>j target</code></td>
      <td><code>000010</code></td>
      <td>—</td>
      <td><code>PC &larr; {{PCPlus4[31:28], target[25:0], 2'b00}}</code></td>
    </tr>
  </tbody>
</table>

<h2>4.3 Main Decoder Truth Table</h2>
<p>
The main decoder (<code>src/main_dec.v</code>) decodes opcode <code>Op[5:0]</code> into all high-level control signals. Unused or invalid opcodes default to deasserting all control signals with <code>ALUOp = 3'b000</code>. Verified in Table 4.2.
</p>

<table class="table-compact">
  <thead>
    <tr>
      <th>Instruction</th>
      <th>Opcode (<code>Op</code>)</th>
      <th><code>RegWrite</code></th>
      <th><code>RegDst</code></th>
      <th><code>ALUSrc</code></th>
      <th><code>Branch</code></th>
      <th><code>MemWrite</code></th>
      <th><code>MemtoReg</code></th>
      <th><code>Jump</code></th>
      <th><code>ZeroExt</code></th>
      <th><code>ALUOp</code></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>R-type (all)</strong></td>
      <td><code>000000</code></td>
      <td class="cell-center">1</td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center"><code>010</code></td>
    </tr>
    <tr>
      <td><strong>lw</strong></td>
      <td><code>100011</code></td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center"><code>000</code></td>
    </tr>
    <tr>
      <td><strong>sw</strong></td>
      <td><code>101011</code></td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center"><code>000</code></td>
    </tr>
    <tr>
      <td><strong>beq</strong></td>
      <td><code>000100</code></td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center"><code>001</code></td>
    </tr>
    <tr>
      <td><strong>addi</strong></td>
      <td><code>001000</code></td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center"><code>000</code></td>
    </tr>
    <tr>
      <td><strong>andi</strong></td>
      <td><code>001100</code></td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">1</td>
      <td class="cell-center"><code>011</code></td>
    </tr>
    <tr>
      <td><strong>ori</strong></td>
      <td><code>001101</code></td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">1</td>
      <td class="cell-center"><code>100</code></td>
    </tr>
    <tr>
      <td><strong>xori</strong></td>
      <td><code>001110</code></td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">1</td>
      <td class="cell-center"><code>101</code></td>
    </tr>
    <tr>
      <td><strong>j</strong></td>
      <td><code>000010</code></td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">1</td>
      <td class="cell-center">0</td>
      <td class="cell-center"><code>000</code></td>
    </tr>
    <tr class="highlight-row">
      <td><em>unknown (default)</em></td>
      <td><code>111111</code></td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center">0</td>
      <td class="cell-center"><code>000</code></td>
    </tr>
  </tbody>
</table>

<h2>4.4 ALU Decoder Truth Table &amp; <code>ALUControl</code> Encoding</h2>
<p>
The ALU decoder (<code>src/alu_dec.v</code>) inspects <code>ALUOp[2:0]</code> and <code>Funct[5:0]</code>. In accordance with Milestone 1 RTL Polish, both the inner R-type default and outer ALUOp default evaluate to <code>4'b0010</code> (default = <code>add</code>). Table 4.3 outlines the exact mapping and ALU core operation.
</p>

<table class="table-compact">
  <thead>
    <tr>
      <th><code>ALUOp</code></th>
      <th>Operation Context</th>
      <th><code>Funct</code></th>
      <th><code>ALUControl</code></th>
      <th>ALU Operation (<code>ALUOut</code>)</th>
      <th><code>Zero</code> Flag Behavior</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>000</code></td>
      <td>Add (lw, sw, addi)</td>
      <td>—</td>
      <td><code>0010</code></td>
      <td><code>SrcA + SrcB</code></td>
      <td>1 if result == 0</td>
    </tr>
    <tr>
      <td><code>001</code></td>
      <td>Subtract (beq)</td>
      <td>—</td>
      <td><code>0110</code></td>
      <td><code>SrcA - SrcB</code></td>
      <td><strong>1 if SrcA == SrcB</strong> (branch condition)</td>
    </tr>
    <tr>
      <td><code>011</code></td>
      <td>Bitwise AND (andi)</td>
      <td>—</td>
      <td><code>0000</code></td>
      <td><code>SrcA &amp; SrcB</code></td>
      <td>1 if result == 0</td>
    </tr>
    <tr>
      <td><code>100</code></td>
      <td>Bitwise OR (ori)</td>
      <td>—</td>
      <td><code>0001</code></td>
      <td><code>SrcA | SrcB</code></td>
      <td>1 if result == 0</td>
    </tr>
    <tr>
      <td><code>101</code></td>
      <td>Bitwise XOR (xori)</td>
      <td>—</td>
      <td><code>0100</code></td>
      <td><code>SrcA ^ SrcB</code></td>
      <td>1 if result == 0</td>
    </tr>
    <tr>
      <td><code>010</code></td>
      <td>R-type add</td>
      <td><code>100000</code></td>
      <td><code>0010</code></td>
      <td><code>SrcA + SrcB</code></td>
      <td>1 if result == 0</td>
    </tr>
    <tr>
      <td><code>010</code></td>
      <td>R-type sub</td>
      <td><code>100010</code></td>
      <td><code>0110</code></td>
      <td><code>SrcA - SrcB</code></td>
      <td>1 if result == 0</td>
    </tr>
    <tr>
      <td><code>010</code></td>
      <td>R-type and</td>
      <td><code>100100</code></td>
      <td><code>0000</code></td>
      <td><code>SrcA &amp; SrcB</code></td>
      <td>1 if result == 0</td>
    </tr>
    <tr>
      <td><code>010</code></td>
      <td>R-type or</td>
      <td><code>100101</code></td>
      <td><code>0001</code></td>
      <td><code>SrcA | SrcB</code></td>
      <td>1 if result == 0</td>
    </tr>
    <tr>
      <td><code>010</code></td>
      <td>R-type xor</td>
      <td><code>100110</code></td>
      <td><code>0100</code></td>
      <td><code>SrcA ^ SrcB</code></td>
      <td>1 if result == 0</td>
    </tr>
    <tr>
      <td><code>010</code></td>
      <td>R-type nor</td>
      <td><code>100111</code></td>
      <td><code>0011</code></td>
      <td><code>~(SrcA | SrcB)</code></td>
      <td>1 if result == 0</td>
    </tr>
    <tr>
      <td><code>010</code></td>
      <td>R-type sll (shift left logical)</td>
      <td><code>000000</code></td>
      <td><code>1000</code></td>
      <td><code>SrcB &lt;&lt; shamt</code></td>
      <td>1 if result == 0</td>
    </tr>
    <tr>
      <td><code>010</code></td>
      <td>R-type srl (shift right logical)</td>
      <td><code>000010</code></td>
      <td><code>1001</code></td>
      <td><code>SrcB &gt;&gt; shamt</code></td>
      <td>1 if result == 0</td>
    </tr>
    <tr>
      <td><code>010</code></td>
      <td>R-type sra (shift right arithmetic)</td>
      <td><code>000011</code></td>
      <td><code>1010</code></td>
      <td><code>$signed(SrcB) &gt;&gt;&gt; shamt</code></td>
      <td>1 if result == 0</td>
    </tr>
    <tr class="highlight-row">
      <td><code>010</code></td>
      <td>R-type Unknown Funct (Default)</td>
      <td><em>any other</em></td>
      <td><code>0010</code></td>
      <td><code>SrcA + SrcB</code> (Default Add)</td>
      <td>1 if result == 0</td>
    </tr>
    <tr class="highlight-row">
      <td><em>other</em></td>
      <td>Unknown ALUOp (Default)</td>
      <td>—</td>
      <td><code>0010</code></td>
      <td><code>SrcA + SrcB</code> (Default Add)</td>
      <td>1 if result == 0</td>
    </tr>
  </tbody>
</table>

<div class="page-break"></div>

<!-- ==================== SECTION 5: TEST PROGRAMS & RESULTS ==================== -->
<h1>5. Test Programs &amp; Expected Results</h1>

<h2>5.1 Milestone 1 Hazard-Free Software Spacing Rules</h2>
<p>
Because Milestone 1 does not incorporate hazard detection or forwarding hardware, software programs must be structured to prevent data and control hazards according to strict rules:
</p>
<ul>
  <li>
    <strong>RAW Register Dependency (including load-use):</strong> If an instruction writes a register, any subsequent dependent instruction must be separated by at least <strong>2 independent instructions or 2 <code>nop</code>s</strong>. A dependent instruction placed 3rd can safely read the new value because the register file completes writeback on the falling edge (<code>negedge clk</code>) in the first half of the cycle, allowing the combinational read in the second half of the cycle to observe the updated value.
  </li>
  <li>
    <strong>Branch Delay (<code>beq</code>):</strong> Branch decisions are resolved in the Memory (MEM) stage. Exactly <strong>3 <code>nop</code>s</strong> must follow every <code>beq</code> instruction, as three sequential instructions will already have entered the pipeline stages (IF, ID, EX) before the branch redirect takes effect.
  </li>
  <li>
    <strong>Jump Delay (<code>j</code>):</strong> Unconditional jumps are resolved in the Decode (ID) stage. Exactly <strong>1 <code>nop</code></strong> must follow every <code>j</code> instruction to flush the single sequential instruction fetched during the jump's decode cycle.
  </li>
  <li>
    <strong>MARS Configuration:</strong> Hex machine files were compiled using MARS (MIPS Assembler and Runtime Simulator) configured with <em>Compact, Text at Address 0</em> memory model to align word addresses starting at <code>0x00000000</code>.
  </li>
</ul>

<h2>5.2 Test Program 1: Arithmetic, Logic &amp; Shift Verification</h2>
<p>
Test Program 1 (provided in spec §3.8) validates standard arithmetic (<code>add</code>, <code>sub</code>, <code>addi</code>), logical operations (<code>and</code>, <code>or</code>, <code>xor</code>), and all three shift variants (<code>sll</code>, <code>srl</code>, <code>sra</code>).
</p>

<table class="table-compact">
  <thead>
    <tr>
      <th>PC (Hex)</th>
      <th>Machine Hex Word</th>
      <th>Assembly Instruction</th>
      <th>Expected Register / Datapath Effect</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><code>0x00</code></td><td><code>20080005</code></td><td><code>addi $t0, $zero, 5</code></td><td><code>$t0 (r8) = 5 (0x00000005)</code></td></tr>
    <tr><td><code>0x04</code></td><td><code>2009000A</code></td><td><code>addi $t1, $zero, 10</code></td><td><code>$t1 (r9) = 10 (0x0000000A)</code></td></tr>
    <tr><td><code>0x08</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>No state change (RAW spacing slot 1)</td></tr>
    <tr><td><code>0x0C</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>No state change (RAW spacing slot 2)</td></tr>
    <tr><td><code>0x10</code></td><td><code>01095020</code></td><td><code>add  $t2, $t0, $t1</code></td><td><code>$t2 (r10) = 5 + 10 = 15 (0x0000000F)</code></td></tr>
    <tr><td><code>0x14</code></td><td><code>01285822</code></td><td><code>sub  $t3, $t1, $t0</code></td><td><code>$t3 (r11) = 10 - 5 = 5 (0x00000005)</code></td></tr>
    <tr><td><code>0x18</code></td><td><code>01096024</code></td><td><code>and  $t4, $t0, $t1</code></td><td><code>$t4 (r12) = 5 &amp; 10 = 0 (0x00000000)</code></td></tr>
    <tr><td><code>0x1C</code></td><td><code>01096825</code></td><td><code>or   $t5, $t0, $t1</code></td><td><code>$t5 (r13) = 5 | 10 = 15 (0x0000000F)</code></td></tr>
    <tr><td><code>0x20</code></td><td><code>01097026</code></td><td><code>xor  $t6, $t0, $t1</code></td><td><code>$t6 (r14) = 5 ^ 10 = 15 (0x0000000F)</code></td></tr>
    <tr><td><code>0x24</code></td><td><code>00097880</code></td><td><code>sll  $t7, $t1, 2</code></td><td><code>$t7 (r15) = 10 &lt;&lt; 2 = 40 (0x00000028)</code></td></tr>
    <tr><td><code>0x28</code></td><td><code>00098042</code></td><td><code>srl  $s0, $t1, 1</code></td><td><code>$s0 (r16) = 10 &gt;&gt; 1 = 5 (0x00000005)</code></td></tr>
    <tr><td><code>0x2C</code></td><td><code>00098843</code></td><td><code>sra  $s1, $t1, 1</code></td><td><code>$s1 (r17) = 10 &gt;&gt;&gt; 1 = 5 (0x00000005)</code></td></tr>
  </tbody>
</table>

<div class="callout avoid-break">
  <div class="callout-title">Program 1 Expected vs. Actual Final Register State:</div>
  <code>$t0=5</code>, <code>$t1=10</code>, <code>$t2=15</code>, <code>$t3=5</code>, <code>$t4=0</code>, <code>$t5=15</code>, <code>$t6=15</code>, <code>$t7=40</code>, <code>$s0=5</code>, <code>$s1=5</code>.
</div>

<div class="console-box avoid-break">
=== Final Register Values (program1) ===<br>
$t0 (r8)  = 5 (0x00000005)<br>
$t1 (r9)  = 10 (0x0000000a)<br>
$t2 (r10) = 15 (0x0000000f)<br>
$t3 (r11) = 5 (0x00000005)<br>
$t4 (r12) = 0 (0x00000000)<br>
$t5 (r13) = 15 (0x0000000f)<br>
$t6 (r14) = 15 (0x0000000f)<br>
$t7 (r15) = 40 (0x00000028)<br>
$s0 (r16) = 5 (0x00000005)<br>
$s1 (r17) = 5 (0x00000005)<br>
PASS tb_mips program1<br>
$finish called at time : 2016 ns
</div>

<h2>5.3 Test Program 2: Advanced Control, Branching &amp; Memory Verification</h2>
<p>
Test Program 2 comprehensively tests all ISA capabilities not exercised in Program 1:
</p>
<ul>
  <li><strong>Memory Instructions:</strong> Synchronous store (<code>sw</code>) and asynchronous load (<code>lw</code>) to data memory addresses.</li>
  <li><strong>Control Flow:</strong> Both an <em>untaken</em> branch (fallthrough) and a <em>taken</em> branch (skipping instruction <code>addi $s2, $zero, 99</code>), plus unconditional jump (<code>j</code>, skipping <code>addi $s3, $zero, 88</code>).</li>
  <li><strong>Zero-Extension &amp; Bit 15:</strong> <code>andi</code> with bit 15 = 1 (<code>0x800F</code>) proves zero-extension operates correctly rather than sign-extending into negative values.</li>
  <li><strong>Negative Arithmetic:</strong> <code>addi</code> with negative immediate (<code>-12</code> $\rightarrow$ <code>0xFFFFFFF4</code>) and negative arithmetic shift (<code>sra</code> of <code>0xFFFFFFF4</code> by 2 $\rightarrow$ <code>0xFFFFFFFD</code> = -3).</li>
  <li><strong>Bitwise Logic:</strong> <code>nor</code>, <code>ori</code>, and <code>xori</code>.</li>
</ul>

<table class="table-compact">
  <thead>
    <tr>
      <th>PC</th>
      <th>Machine Hex Word</th>
      <th>Assembly Instruction</th>
      <th>Expected Register / Memory Effect</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><code>0x00</code></td><td><code>2008fff4</code></td><td><code>addi $t0, $zero, -12</code></td><td><code>$t0 = 0xFFFFFFF4 (-12)</code> (sign extension)</td></tr>
    <tr><td><code>0x04</code></td><td><code>340900ff</code></td><td><code>ori  $t1, $zero, 0x00FF</code></td><td><code>$t1 = 0x000000FF (255)</code></td></tr>
    <tr><td><code>0x08</code></td><td><code>380af0f0</code></td><td><code>xori $t2, $zero, 0xF0F0</code></td><td><code>$t2 = 0x0000F0F0</code> (zero extension)</td></tr>
    <tr><td><code>0x0C</code></td><td><code>310b800f</code></td><td><code>andi $t3, $t0, 0x800F</code></td><td><code>$t3 = 0xFFFFFFF4 &amp; 0x0000800F = 0x00008004</code> (proves ZeroExt!)</td></tr>
    <tr><td><code>0x10</code></td><td><code>352c0f00</code></td><td><code>ori  $t4, $t1, 0x0F00</code></td><td><code>$t4 = 0x000000FF | 0x00000F00 = 0x00000FFF</code></td></tr>
    <tr><td><code>0x14</code></td><td><code>394dffff</code></td><td><code>xori $t5, $t2, 0xFFFF</code></td><td><code>$t5 = 0x0000F0F0 ^ 0x0000FFFF = 0x00000F0F</code></td></tr>
    <tr><td><code>0x18</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>Spacing slot before $t4 read</td></tr>
    <tr><td><code>0x1C</code></td><td><code>016c7027</code></td><td><code>nor  $t6, $t3, $t4</code></td><td><code>$t6 = ~(0x00008004 | 0x00000FFF) = 0xFFFF7000</code></td></tr>
    <tr><td><code>0x20</code></td><td><code>00087883</code></td><td><code>sra  $t7, $t0, 2</code></td><td><code>$t7 = 0xFFFFFFF4 &gt;&gt;&gt; 2 = 0xFFFFFFFD (-3)</code> (negative sra)</td></tr>
    <tr><td><code>0x24</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>Spacing slot before $t6 store</td></tr>
    <tr><td><code>0x28</code></td><td><code>ac0e0010</code></td><td><code>sw   $t6, 16($zero)</code></td><td><code>Mem[16] (word 4) &larr; 0xFFFF7000</code></td></tr>
    <tr><td><code>0x2C</code></td><td><code>ac0d0014</code></td><td><code>sw   $t5, 20($zero)</code></td><td><code>Mem[20] (word 5) &larr; 0x00000F0F</code></td></tr>
    <tr><td><code>0x30</code></td><td><code>8c100010</code></td><td><code>lw   $s0, 16($zero)</code></td><td><code>$s0 &larr; Mem[16] = 0xFFFF7000</code></td></tr>
    <tr><td><code>0x34</code></td><td><code>8c110014</code></td><td><code>lw   $s1, 20($zero)</code></td><td><code>$s1 &larr; Mem[20] = 0x00000F0F</code></td></tr>
    <tr><td><code>0x38</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>Load-use spacing slot 1</td></tr>
    <tr><td><code>0x3C</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>Load-use spacing slot 2</td></tr>
    <tr><td><code>0x40</code></td><td><code>12110003</code></td><td><code>beq  $s0, $s1, skip_err</code></td><td><strong>NOT TAKEN</strong> (0xFFFF7000 != 0x00000F0F) &rarr; fallthrough</td></tr>
    <tr><td><code>0x44</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>Branch delay slot 1</td></tr>
    <tr><td><code>0x48</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>Branch delay slot 2</td></tr>
    <tr><td><code>0x4C</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>Branch delay slot 3</td></tr>
    <tr><td><code>0x50</code></td><td><code>20120001</code></td><td><code>addi $s2, $zero, 1</code></td><td><code>$s2 = 1</code> (proves untaken branch executed)</td></tr>
    <tr><td><code>0x54</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>Spacing slot 1</td></tr>
    <tr><td><code>0x58</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>Spacing slot 2</td></tr>
    <tr><td><code>0x5C</code></td><td><code>120e0004</code></td><td><code>beq  $s0, $t6, target_ok</code></td><td><strong>TAKEN</strong> (0xFFFF7000 == 0xFFFF7000) &rarr; target PC = 0x70</td></tr>
    <tr><td><code>0x60</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>Branch delay slot 1</td></tr>
    <tr><td><code>0x64</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>Branch delay slot 2</td></tr>
    <tr><td><code>0x68</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>Branch delay slot 3</td></tr>
    <tr class="highlight-row"><td><code>0x6C</code></td><td><code>20120063</code></td><td><code>addi $s2, $zero, 99</code></td><td><strong>SKIPPED BY BRANCH</strong> (<code>$s2</code> remains 1)</td></tr>
    <tr><td><code>0x70</code></td><td><code>20130007</code></td><td><code>addi $s3, $zero, 7</code></td><td><code>$s3 = 7</code> (branch target executed)</td></tr>
    <tr><td><code>0x74</code></td><td><code>08000020</code></td><td><code>j    finish</code></td><td><strong>TAKEN JUMP</strong> &rarr; target PC = 0x80</td></tr>
    <tr><td><code>0x78</code></td><td><code>00000000</code></td><td><code>nop</code></td><td>Jump delay slot 1</td></tr>
    <tr class="highlight-row"><td><code>0x7C</code></td><td><code>20130058</code></td><td><code>addi $s3, $zero, 88</code></td><td><strong>SKIPPED BY JUMP</strong> (<code>$s3</code> remains 7)</td></tr>
    <tr><td><code>0x80</code></td><td><code>ac130018</code></td><td><code>sw   $s3, 24($zero)</code></td><td><code>Mem[24] (word 6) &larr; 7</code> (jump destination executed)</td></tr>
  </tbody>
</table>

<div class="console-box avoid-break">
=== Final Register Values (program2) ===<br>
$t0 (r8)  = -12 (0xfffffff4)<br>
$t1 (r9)  = 255 (0x000000ff)<br>
$t2 (r10) = 61680 (0x0000f0f0)<br>
$t3 (r11) = 32772 (0x00008004)<br>
$t4 (r12) = 4095 (0x00000fff)<br>
$t5 (r13) = 3855 (0x00000f0f)<br>
$t6 (r14) = -36864 (0xffff7000)<br>
$t7 (r15) = -3 (0xfffffffd)<br>
$s0 (r16) = -36864 (0xffff7000)<br>
$s1 (r17) = 3855 (0x00000f0f)<br>
$s2 (r18) = 1 (0x00000001)<br>
$s3 (r19) = 7 (0x00000007)<br>
=== Final Data Memory Values (program2) ===<br>
Mem[16] (word 4) = 0xffff7000<br>
Mem[20] (word 5) = 0x00000f0f<br>
Mem[24] (word 6) = 0x00000007<br>
PASS tb_mips program2<br>
$finish called at time : 2016 ns
</div>

<div class="page-break"></div>

<!-- ==================== SECTION 6: RTL & TB CODE SNIPPETS ==================== -->
<h1>6. RTL &amp; Testbench Code Snippets</h1>
<p>
The following excerpts showcase the key structural, control, and self-checking verification mechanisms implemented in the repository.
</p>

<h2>6.1 Top-Level Structural Wiring (<code>src/mips.v</code>)</h2>
<pre><code>module mips #(
    parameter IMEM_FILE = "program1.hex"  
) (
    input  wire clk,
    input  wire reset
);
    wire [5:0]  OpD, FunctD;
    wire        RegWriteD, MemtoRegD, MemWriteD, BranchD;
    wire [3:0]  ALUControlD;
    wire        ALUSrcD, RegDstD, JumpD, ZeroExtD;
    wire [31:0] PCF, InstrF, ALUOutM, WriteDataM, ReadDataM;
    wire        MemWriteM;

    imem #(.MEMFILE(IMEM_FILE)) imem (.A(PCF), .RD(InstrF));
    dmem dmem (.clk(clk), .WE(MemWriteM), .A(ALUOutM), .WD(WriteDataM), .RD(ReadDataM));
   
    control_unit cu (
        .Op(OpD), .Funct(FunctD), .RegWriteD(RegWriteD), .MemtoRegD(MemtoRegD),
        .MemWriteD(MemWriteD), .BranchD(BranchD), .ALUControlD(ALUControlD),
        .ALUSrcD(ALUSrcD), .RegDstD(RegDstD), .JumpD(JumpD), .ZeroExtD(ZeroExtD)
    );
   
    datapath dp (
        .clk(clk), .reset(reset),
        .RegWriteD(RegWriteD), .MemtoRegD(MemtoRegD), .MemWriteD(MemWriteD),
        .BranchD(BranchD), .ALUControlD(ALUControlD), .ALUSrcD(ALUSrcD),
        .RegDstD(RegDstD), .JumpD(JumpD), .ZeroExtD(ZeroExtD),
        .OpD(OpD), .FunctD(FunctD), .PCF(PCF), .InstrF(InstrF),
        .ALUOutM(ALUOutM), .WriteDataM(WriteDataM), .MemWriteM(MemWriteM), .ReadDataM(ReadDataM)
    );
endmodule</code></pre>

<h2>6.2 Next-PC Priority Multiplexer &amp; Jump Target in <code>src/datapath.v</code></h2>
<pre><code>// Jump target concatenation in Decode stage
assign PCJumpD = {{PCPlus4D[31:28], InstrD[25:0], 2'b00}};

// Priority Next-PC selection: JumpD > PCSrcM > PCPlus4F
mux2 #(.WIDTH(32)) pc_br_mux (
    .d0(PCPlus4F),
    .d1(PCBranchM),
    .s(PCSrcM),
    .y(PCNextBrF)
);

mux2 #(.WIDTH(32)) pc_jmp_mux (
    .d0(PCNextBrF),
    .d1(PCJumpD),
    .s(JumpD),
    .y(PCNextF)
);</code></pre>

<h2>6.3 Register File: Falling-Edge Write &amp; Immutability of <code>$zero</code> (<code>src/regfile.v</code>)</h2>
<pre><code>reg [31:0] rf [0:31]; 
integer i;

initial begin 
    for(i=0; i&lt;32; i=i+1) rf[i] = 32'd0;
end

always @(negedge clk) begin
    if (WE3 == 1'b1 &amp;&amp; A3 != 5'b00000)
        rf[A3] &lt;= WD3;
end

// Asynchronous combinational dual read; register 0 always reads 0
assign RD1 = (A1 != 5'b00000) ? rf[A1] : 32'd0;
assign RD2 = (A2 != 5'b00000) ? rf[A2] : 32'd0;</code></pre>

<h2>6.4 32-bit ALU Core with 9 Operations &amp; Arithmetic Shifts (<code>src/alu.v</code>)</h2>
<pre><code>always @(*) begin 
    case (ALUControl)
        4'b0010: ALUOut = SrcA + SrcB;                      // add
        4'b0110: ALUOut = SrcA - SrcB;                      // sub
        4'b0000: ALUOut = SrcA &amp; SrcB;                      // and
        4'b0001: ALUOut = SrcA | SrcB;                      // or
        4'b0100: ALUOut = SrcA ^ SrcB;                      // xor
        4'b0011: ALUOut = ~(SrcA | SrcB);                   // nor
        4'b1000: ALUOut = SrcB &lt;&lt; shamt;                    // sll
        4'b1001: ALUOut = SrcB &gt;&gt; shamt;                    // srl
        4'b1010: ALUOut = $signed(SrcB) &gt;&gt;&gt; shamt;          // sra
        default: ALUOut = 32'd0;
    endcase
end

assign Zero = (ALUOut == 32'd0);</code></pre>

<h2>6.5 Self-Checking Testbench Methodology (Excerpt from <code>tb/tb_alu.v</code>)</h2>
<pre><code>task check_alu;
    input [31:0] a_in, b_in;
    input [3:0]  ctrl_in;
    input [4:0]  shamt_in;
    input [31:0] exp_out;
    input        exp_zero;
    input [63:0] name;
    begin
        SrcA = a_in; SrcB = b_in; ALUControl = ctrl_in; shamt = shamt_in; #1;
        if (ALUOut !== exp_out || Zero !== exp_zero) begin
            $display("FAIL %s: ALUOut=0x%08h (exp 0x%08h), Zero=%b (exp %b)",
                     name, ALUOut, exp_out, Zero, exp_zero);
            errors = errors + 1;
        end
    end
endtask</code></pre>

<div class="page-break"></div>

<!-- ==================== SECTION 7: SIMULATION RESULTS & WAVEFORMS ==================== -->
<h1>7. Simulation Results &amp; Waveforms</h1>

<h2>7.1 Comprehensive Verification Summary Table</h2>
<p>
Every single module was verified through dedicated self-checking testbenches using Vivado Simulator CLI (<code>xvlog</code>, <code>xelab</code>, <code>xsim</code>). Table 7.1 shows that all 18 testbenches achieved <strong>100% PASS</strong> status with zero errors.
</p>

<table>
  <thead>
    <tr>
      <th>#</th>
      <th>Testbench</th>
      <th>Verification Scope &amp; Key Test Cases Verified</th>
      <th>Status</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>1</td><td><code>tb_adder</code></td><td>Zero operands, normal addition, wrap-around overflow, large 32-bit arithmetic additions.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>2</td><td><code>tb_alu</code></td><td>All 9 operations (add, sub, and, or, xor, nor, sll, srl, sra), Zero=1/Zero=0, negative sra sign preservation.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>3</td><td><code>tb_alu_dec</code></td><td>5 fixed ALUOps (000, 001, 011, 100, 101), 9 R-type Functs, unknown Funct, and ALUOp=110/111 default add.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>4</td><td><code>tb_control_unit</code></td><td>All 17 supported instructions + nop + unknown opcode (6'b111111); full datapath control coverage.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>5</td><td><code>tb_dmem</code></td><td>Initial 0 read, synchronous write at A=8, WE=0 overwrite rejection, unwritten word A=4, boundary word A=252.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>6</td><td><code>tb_ex_mem</code></td><td>Async reset clearing all 9 outputs, posedge capture of all 9 fields, individual 1-bit signal isolation, mid-run async reset.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>7</td><td><code>tb_id_ex</code></td><td>Async reset clearing all 13 outputs, posedge pass-through with ALUControlD=1010, isolated 1-bit control tests, mid-run reset.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>8</td><td><code>tb_if_id</code></td><td>t=0 initialization, hold before posedge, posedge capture of InstrD and PCPlus4D, immediate mid-run async reset.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>9</td><td><code>tb_imem</code></td><td>Reads from imem_test.hex at aligned addresses (A=0, 4, 12), unaligned word mapping (A=13), uninitialized (A=16, 256).</td><td class="cell-pass">PASS</td></tr>
    <tr><td>10</td><td><code>tb_main_dec</code></td><td>All 9 valid opcodes (R-type, lw, sw, beq, addi, andi, ori, xori, j) plus unknown opcode 6'b111111 (all 0s).</td><td class="cell-pass">PASS</td></tr>
    <tr><td>11</td><td><code>tb_mem_wb</code></td><td>Async reset clearing all 5 outputs, posedge capture, opposite patterns on RegWriteM/MemtoRegM (1,0 vs 0,1), mid-run reset.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>12</td><td><code>tb_mux2</code></td><td>Select s=0 and s=1 for 32-bit datapath width and 5-bit register destination address width.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>13</td><td><code>tb_pc_reg</code></td><td>Reset value PC=0, posedge synchronous update, value hold between edges, mid-run asynchronous reset clearing.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>14</td><td><code>tb_regfile</code></td><td>Sync negedge writes to $t0 (8) &amp; $t1 (9), dual-reading, same-cycle write-then-read, $zero immutability, WE3=0 protection.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>15</td><td><code>tb_signext</code></td><td>Positive/negative 16-bit immediate sign-extension vs. zero-extension mode (zeroext=1 vs 0).</td><td class="cell-pass">PASS</td></tr>
    <tr><td>16</td><td><code>tb_sl2</code></td><td>Shift left by 2 operations, zero padding of lowest 2 bits, large word overflow wrapping.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>17</td><td><code>tb_datapath</code></td><td>Multi-stage pipeline integration, sequential PC advancement, instruction propagation, ALU execution, and register file latching.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>18a</td><td><code>tb_mips (Prog 1)</code></td><td>Full top-level processor execution of program1; arithmetic, logic, and shifts match expected register state.</td><td class="cell-pass">PASS</td></tr>
    <tr><td>18b</td><td><code>tb_mips (Prog 2)</code></td><td>Full top-level processor execution of program2; load/store, taken/untaken beq, jump, and zero-extension match.</td><td class="cell-pass">PASS</td></tr>
  </tbody>
</table>

<div class="page-break"></div>

<h2>7.2 Individual Module Simulation Waveforms</h2>
<p>
The following waveform captures demonstrate the exact timing, control responses, and boundary handling for each individual RTL building block.
</p>

<!-- Module Waveforms Grid -->
<div class="figure avoid-break">
  <img src="{waves['if_id']}" alt="IF/ID Waveform">
  <div class="figure-caption">
    <strong>Figure 7.1:</strong> <code>if_id</code> Pipeline Register Waveform — Demonstrates initial async reset clearing <code>InstrD</code>/<code>PCPlus4D</code>, values holding before clock edge, posedge capture of instruction words (<code>0x20080005</code>), and immediate mid-run async reset clearing.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['id_ex']}" alt="ID/EX Waveform">
  <div class="figure-caption">
    <strong>Figure 7.2:</strong> <code>id_ex</code> Pipeline Register Waveform — Confirms reset clears all 13 output signals, simultaneous posedge propagation of data words and <code>ALUControlD=4'b1010</code>, isolated 1-bit control tests, and mid-run async reset.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['ex_mem']}" alt="EX/MEM Waveform">
  <div class="figure-caption">
    <strong>Figure 7.3:</strong> <code>ex_mem</code> Pipeline Register Waveform — Validates posedge transfer of <code>ALUOutE</code>, <code>WriteDataE</code>, <code>PCBranchE</code>, <code>WriteRegE</code>, and <code>ZeroE</code>, followed by isolated control flag tests.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['mem_wb']}" alt="MEM/WB Waveform">
  <div class="figure-caption">
    <strong>Figure 7.4:</strong> <code>mem_wb</code> Pipeline Register Waveform — Confirms clean transfer of <code>ReadDataM</code>, <code>ALUOutM</code>, and destination register <code>WriteRegM</code>, along with alternating <code>RegWriteM</code>/<code>MemtoRegM</code> patterns (1,0 then 0,1).
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['regfile']}" alt="Register File Waveform">
  <div class="figure-caption">
    <strong>Figure 7.5:</strong> <code>regfile</code> 32x32 Register File Waveform — Demonstrates falling-edge writes (<code>negedge clk</code>) to registers <code>$t0</code> and <code>$t1</code>, dual combinational read on <code>RD1</code>/<code>RD2</code>, same-cycle write-then-read, <code>$zero</code> write rejection, and <code>WE3=0</code> write prevention.
  </div>
</div>

<div class="page-break"></div>

<div class="figure avoid-break">
  <img src="{waves['alu']}" alt="ALU Waveform">
  <div class="figure-caption">
    <strong>Figure 7.6:</strong> <code>alu</code> 32-bit Core Waveform — Shows verification across all 9 ALU operations, active-high <code>Zero</code> flag generation on equal subtraction (50 - 50 = 0), and sign-preserving arithmetic right shift of negative values (<code>0xFFFFFFF0 &gt;&gt;&gt; 2 = 0xFFFFFFFC</code>).
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['main_dec']}" alt="Main Decoder Waveform">
  <div class="figure-caption">
    <strong>Figure 7.7:</strong> <code>main_dec</code> Main Decoder Waveform — Verifies combinational control generation across all 9 opcodes (R-type, lw, sw, beq, addi, andi, ori, xori, j) and safe all-zero default on invalid opcode <code>6'b111111</code>.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['alu_dec']}" alt="ALU Decoder Waveform">
  <div class="figure-caption">
    <strong>Figure 7.8:</strong> <code>alu_dec</code> ALU Decoder Waveform — Verifies fixed <code>ALUOp</code> decoding, all 9 R-type Funct decodings, and the revised default <code>4'b0010</code> (add) for unknown Funct codes and invalid ALUOp states.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['control_unit']}" alt="Control Unit Waveform">
  <div class="figure-caption">
    <strong>Figure 7.9:</strong> <code>control_unit</code> Unified Control Waveform — Shows integration of main decoder and ALU decoder across all 17 supported instructions, <code>nop</code> (sll), and unknown opcode.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['dmem_write']}" alt="Data Memory Write Waveform">
  <div class="figure-caption">
    <strong>Figure 7.10a:</strong> <code>dmem</code> Synchronous Write Waveform — Shows synchronous write of <code>0xDEADBEEF</code> to byte address 8 on <code>posedge clk</code> with <code>WE=1</code>.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['dmem_protect']}" alt="Data Memory Protection Waveform">
  <div class="figure-caption">
    <strong>Figure 7.10b:</strong> <code>dmem</code> Write-Inhibit &amp; Uninitialized Read Waveform — Demonstrates write protection with <code>WE=0</code> preserving address 8 data (<code>0xDEADBEEF</code>) against overwrite attempts, followed by combinational readout of unwritten address <code>A=4</code> (returning 0).
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['dmem_read']}" alt="Data Memory Read Waveform">
  <div class="figure-caption">
    <strong>Figure 7.11:</strong> <code>dmem</code> Boundary Word Access Waveform — Demonstrates writing and combinational data readout at boundary word address <code>A=252</code> (word 63, writes/reads <code>0xCAFE0001</code>).
  </div>
</div>

<div class="page-break"></div>

<div class="figure avoid-break">
  <img src="{waves['imem']}" alt="Instruction Memory Waveform">
  <div class="figure-caption">
    <strong>Figure 7.12:</strong> <code>imem</code> Instruction Memory Waveform — Verifies hex file reading from <code>imem_test.hex</code> at aligned byte addresses <code>A=0</code> (<code>0x20080005</code>), <code>A=4</code> (<code>0x2009000A</code>), unaligned address <code>A=13</code> (maps to word 3: <code>0x01095020</code>), and uninitialized addresses.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['signext']}" alt="Sign Extension Waveform">
  <div class="figure-caption">
    <strong>Figure 7.13:</strong> <code>signext</code> Extension Unit Waveform — Contrasts sign extension of negative immediate <code>0xFFFB</code> to <code>0xFFFFFFFB</code> (when <code>zeroext=0</code>) versus zero extension to <code>0x0000FFFB</code> (when <code>zeroext=1</code>).
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['pc_reg_run']}" alt="PC Register Synchronous Update Waveform">
  <div class="figure-caption">
    <strong>Figure 7.14a:</strong> <code>pc_reg</code> Synchronous PC Update Waveform — Shows synchronous PC update on <code>posedge clk</code> (advancing from 0 to 4) and stable value hold across cycles.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['pc_reg_reset']}" alt="PC Register Asynchronous Reset Waveform">
  <div class="figure-caption">
    <strong>Figure 7.14b:</strong> <code>pc_reg</code> Asynchronous Reset Waveform — Demonstrates mid-run active-high asynchronous reset immediately clearing <code>PC</code> from <code>0x00000010</code> back to <code>0x00000000</code>.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['adder']}" alt="Adder Waveform">
  <div class="figure-caption">
    <strong>Figure 7.15:</strong> <code>adder</code> 32-bit Adder Waveform — Validates sequential increments (0 + 4 = 4), branch target addition (12 + 4 = 16), and wrap-around arithmetic overflow (0xFFFFFFFF + 1 = 0).
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['mux2']}" alt="Multiplexer Waveform">
  <div class="figure-caption">
    <strong>Figure 7.16:</strong> <code>mux2</code> Parameterized Multiplexer Waveform — Tests 32-bit datapath multiplexing (<code>s=0</code> selects <code>d0</code>, <code>s=1</code> selects <code>d1</code>) and 5-bit register destination multiplexing.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['sl2']}" alt="Shift-Left-2 Waveform">
  <div class="figure-caption">
    <strong>Figure 7.17:</strong> <code>sl2</code> Shift-Left-2 Waveform — Demonstrates word alignment by shifting 32-bit offsets left by 2 bits with zero insertion (<code>1 &lt;&lt; 2 = 4</code>, <code>3 &lt;&lt; 2 = 12</code>).
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['datapath']}" alt="Datapath Waveform">
  <div class="figure-caption">
    <strong>Figure 7.18:</strong> <code>datapath</code> Integrated Pipeline Waveform — Multi-stage integration showing instruction flow through fetch, decode, execute, memory, and writeback with register file latching.
  </div>
</div>

<div class="page-break"></div>

<h2>7.3 Top-Level Pipeline Waveforms — Program 1</h2>
<p>
Figure 7.19 displays the end-to-end execution of Test Program 1 on the top-level <code>mips</code> module. The trace demonstrates clear 5-stage pipeline progression across instructions:
</p>
<ul>
  <li><strong>Cycle 1–2:</strong> Initial reset clears all pipeline registers. At t = 25 ns, <code>PCF = 0x00</code> fetches <code>addi $t0, $zero, 5</code>.</li>
  <li><strong>Cycle 3–4:</strong> Decode and execute stages process <code>$t0 = 5</code>, followed by <code>addi $t1, $zero, 10</code>. Two <code>nop</code> instructions maintain software hazard spacing.</li>
  <li><strong>Cycle 5–12:</strong> Arithmetic instructions (<code>add</code>, <code>sub</code>), logical instructions (<code>and</code>, <code>or</code>, <code>xor</code>), and shift instructions (<code>sll</code>, <code>srl</code>, <code>sra</code>) advance through EX and MEM to write results into registers <code>$t2</code> through <code>$s1</code> on <code>negedge clk</code>.</li>
</ul>

<div class="figure avoid-break">
  <img src="{waves['p1_fetch']}" alt="Program 1 Pipeline Fetch Waveform">
  <div class="figure-caption">
    <strong>Figure 7.19a:</strong> Program 1 Top-Level Pipeline Waveform (Fetch &amp; Decode Phase) — Shows PC progression (<code>0x00 &rarr; 0x04 &rarr; 0x08 &rarr; 0x0C</code>), instruction fetching, and initial pipeline register latching.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['p1_exec']}" alt="Program 1 Pipeline Execution Waveform">
  <div class="figure-caption">
    <strong>Figure 7.19b:</strong> Program 1 Top-Level Pipeline Waveform (Execution Phase) — Shows <code>SrcAE</code> and <code>SrcBE</code> ALU inputs, <code>ALUControlE</code> decoding, and <code>ALUOutE</code> generation for <code>add</code> (15), <code>sub</code> (5), and <code>and</code> (0).
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['p1_wb']}" alt="Program 1 Pipeline Writeback Waveform">
  <div class="figure-caption">
    <strong>Figure 7.19c:</strong> Program 1 Top-Level Pipeline Waveform (Writeback &amp; Shift Phase) — Shows shift executions (<code>sll</code> yielding 40, <code>srl</code> yielding 5, <code>sra</code> yielding 5) and falling-edge register file writebacks to final registers <code>$t0</code>–<code>$s1</code>.
  </div>
</div>

<div class="page-break"></div>

<h2>7.4 Top-Level Pipeline Waveforms — Program 2</h2>
<p>
Figure 7.20 illustrates the complete execution of Test Program 2, highlighting memory transactions, control-flow redirection, and zero-extension:
</p>
<ul>
  <li>
    <strong>Memory Operations (<code>sw</code> and <code>lw</code>):</strong> At t &asymp; 315 ns, <code>sw $t6, 16($zero)</code> writes <code>0xFFFF7000</code> into data memory word 4 (byte address 16). Next, <code>sw $t5, 20($zero)</code> stores <code>0x00000F0F</code> at word 5 (byte address 20). Subsequent <code>lw</code> instructions load these values back into <code>$s0</code> and <code>$s1</code> without corruption.
  </li>
  <li>
    <strong>Untaken Branch (<code>beq $s0, $s1, skip_err</code>):</strong> At PC <code>0x40</code>, <code>$s0</code> (<code>0xFFFF7000</code>) is compared against <code>$s1</code> (<code>0x00000F0F</code>). The subtraction produces a non-zero result; <code>ZeroM = 0</code>, keeping <code>PCSrcM = 0</code>. The processor falls through to execute <code>addi $s2, $zero, 1</code>, setting <code>$s2 = 1</code>.
  </li>
  <li>
    <strong>Taken Branch (<code>beq $s0, $t6, target_ok</code>):</strong> At PC <code>0x5C</code>, <code>$s0</code> equals <code>$t6</code> (both <code>0xFFFF7000</code>). In the MEM stage, <code>ZeroM = 1</code> and <code>BranchM = 1</code> assert <code>PCSrcM = 1</code>. The Next-PC multiplexer redirects fetch to branch target <code>0x70</code>, cleanly skipping the forbidden instruction <code>addi $s2, $zero, 99</code> at PC <code>0x6C</code>.
  </li>
  <li>
    <strong>Unconditional Jump (<code>j finish</code>):</strong> At PC <code>0x74</code>, <code>JumpD = 1</code> immediately forces <code>PCF &larr; 0x80</code> in the ID stage, skipping <code>addi $s3, $zero, 88</code> at PC <code>0x7C</code>. At target <code>0x80</code>, <code>sw $s3, 24($zero)</code> stores final value 7 into memory word 6.
  </li>
</ul>

<div class="figure avoid-break">
  <img src="{waves['p2_w1']}" alt="Program 2 Waveform 1">
  <div class="figure-caption">
    <strong>Figure 7.20a:</strong> Program 2 Pipeline Waveform (Negative Immediate &amp; Zero-Extension) — Demonstrates <code>addi $t0, $zero, -12</code> producing <code>0xFFFFFFF4</code> and <code>andi $t3, $t0, 0x800F</code> zero-extending immediate bit 15 to yield <code>0x00008004</code>.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['p2_w2']}" alt="Program 2 Waveform 2">
  <div class="figure-caption">
    <strong>Figure 7.20b:</strong> Program 2 Pipeline Waveform (Negative SRA &amp; Data Memory Store) — Shows <code>sra $t7, $t0, 2</code> maintaining sign extension to yield <code>0xFFFFFFFD</code> (-3) and store instructions <code>sw</code> writing to data memory.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['p2_w3']}" alt="Program 2 Waveform 3">
  <div class="figure-caption">
    <strong>Figure 7.20c:</strong> Program 2 Pipeline Waveform (Memory Read &amp; Untaken Branch) — Illustrates <code>lw $s0, 16($zero)</code> retrieving <code>0xFFFF7000</code> and <code>beq $s0, $s1</code> evaluating false (<code>PCSrcM = 0</code>), allowing sequential execution of <code>$s2 = 1</code>.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['p2_w4']}" alt="Program 2 Waveform 4">
  <div class="figure-caption">
    <strong>Figure 7.20d:</strong> Program 2 Pipeline Waveform (Taken Branch Resolution) — Shows <code>beq $s0, $t6</code> evaluating true (<code>ZeroM = 1</code>), asserting <code>PCSrcM = 1</code>, and redirecting fetch to PC <code>0x70</code>, successfully skipping <code>$s2 = 99</code>.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['p2_w5']}" alt="Program 2 Waveform 5">
  <div class="figure-caption">
    <strong>Figure 7.20e:</strong> Program 2 Pipeline Waveform (Jump Execution &amp; Target Store) — Shows <code>j finish</code> asserting <code>JumpD = 1</code>, skipping instruction <code>$s3 = 88</code>, and storing final result 7 to <code>Mem[24]</code>.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['p2_w6']}" alt="Program 2 Waveform 6">
  <div class="figure-caption">
    <strong>Figure 7.20f:</strong> Program 2 Pipeline Waveform (Target Fetch &amp; Pipeline Drain) — Demonstrates execution advancing past the jump target (<code>0x80 &rarr; 0x84 ...</code>) and storing final verification words.
  </div>
</div>

<div class="figure avoid-break">
  <img src="{waves['p2_w7']}" alt="Program 2 Waveform 7">
  <div class="figure-caption">
    <strong>Figure 7.20g:</strong> Program 2 Complete Execution Trace (0 to 420 ns) — Comprehensive overview of Program 2 execution showing sequential progression, <code>PCSrcM</code> branch pulse at ~275 ns, and <code>JumpD</code> pulse at ~315 ns.
  </div>
</div>

<div class="page-break"></div>

<!-- ==================== SECTION 8: CONCLUSION ==================== -->
<h1>8. Conclusion &amp; Deliverables Checklist</h1>
<p>
Milestone 1 has successfully implemented and verified the complete 5-stage pipelined MIPS32 processor. All 18 RTL modules compile cleanly with zero warnings, standard port naming, and concise module headers. All 11 leaf testbenches and both integration testbenches pass with 100% self-checking coverage. Test Program 1 and Test Program 2 execute flawlessly with zero hazard stalls or mispredictions.
</p>

<table class="avoid-break">
  <thead>
    <tr>
      <th>Milestone 1 Deliverable Requirement</th>
      <th>Location / Artifact</th>
      <th>Verification Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1. Verilog source code of processor (one module per file, commented)</td>
      <td><code>src/*.v</code> (18 files)</td>
      <td class="cell-pass">Complete (18 / 18 functional modules)</td>
    </tr>
    <tr>
      <td>2. Self-checking testbenches for each module and top-level</td>
      <td><code>tb/*.v</code> (18 files)</td>
      <td class="cell-pass">Complete (18 / 18 testbenches PASS)</td>
    </tr>
    <tr>
      <td>3. Program files (.asm assembly and .hex machine code)</td>
      <td><code>programs/program1.*</code>, <code>programs/program2.*</code></td>
      <td class="cell-pass">Complete (Hex verified against MARS)</td>
    </tr>
    <tr>
      <td>4. Simulation waveforms (screenshots of all modules and top)</td>
      <td><code>waves/</code> (30 high-res PNGs)</td>
      <td class="cell-pass">Complete (All 17 modules + top runs embedded)</td>
    </tr>
    <tr>
      <td>5. Technical Report (PDF with diagrams, tables, waveforms)</td>
      <td><code>report/report.pdf</code></td>
      <td class="cell-pass">Generated &amp; Submission-Ready</td>
    </tr>
    <tr>
      <td>6. Instructions &amp; Setup Documentation</td>
      <td><code>README.txt</code></td>
      <td class="cell-pass">Complete (Root directory)</td>
    </tr>
  </tbody>
</table>

</body>
</html>
"""

html_path = os.path.join(REPORT_DIR, "report.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Report HTML generated successfully at {html_path}!")

# Compile to PDF using headless Chrome
pdf_path = os.path.join(REPORT_DIR, "report.pdf")
chrome_bin = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
html_uri = "file:///" + html_path.replace("\\", "/")

cmd = [
    chrome_bin,
    "--headless=new",
    "--disable-gpu",
    "--run-all-compositor-stages-before-draw",
    "--no-pdf-header-footer",
    f"--print-to-pdf={pdf_path}",
    html_uri
]

print("Rendering PDF with headless Chrome...")
res = subprocess.run(cmd, capture_output=True, text=True)
print("Chrome exit code:", res.returncode)
print("Chrome stdout:", res.stdout)
print("Chrome stderr:", res.stderr)

if os.path.exists(pdf_path):
    print(f"PDF generated successfully! Size: {os.path.getsize(pdf_path)} bytes")
else:
    print("PDF generation failed!")
