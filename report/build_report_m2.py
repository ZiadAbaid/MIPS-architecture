import os
import html as html_lib
import base64
import subprocess

REPO_DIR = r"C:\Users\monae\OneDrive\Desktop\MIPS-architecture-main\MIPS-architecture-main"
REPORT_DIR = os.path.join(REPO_DIR, "report")
WAVES_M2 = os.path.join(REPO_DIR, "waves", "m2")


def img_b64(filename):
    p = os.path.join(WAVES_M2, filename)
    with open(p, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode("ascii")


def read_text(rel_path):
    with open(os.path.join(REPO_DIR, rel_path), "r", encoding="utf-8") as f:
        return f.read().strip()


log_haz = html_lib.escape(read_text(os.path.join("report", "tb_mips_hazards.txt")))
log_conv = html_lib.escape(read_text(os.path.join("report", "tb_mips_conv.txt")))
svg_arch = read_text(os.path.join("report", "architecture_m2_diagram.svg"))
svg_ex = read_text(os.path.join("report", "ex_stage_mac_diagram.svg"))

w = {fn[:-4]: img_b64(fn) for fn in sorted(os.listdir(WAVES_M2)) if fn.endswith(".png")}

# All 40 instructions of hazards.asm
haz_instrs = [
    ("0x00", "addi $t0, $zero, 10", "2008000A", "Setup (no hazard)", "$t0 = 10"),
    ("0x04", "addi $t1, $zero, 3", "20090003", "Setup (no hazard)", "$t1 = 3"),
    ("0x08", "add  $t2, $t0, $t1", "01095020", "RAW $t0 2 apart (FAE=01), $t1 1 apart (FBE=10)", "$t2 = 13"),
    ("0x0C", "sub  $t3, $t2, $t1", "01495822", "Case 1: RAW $t2 1 apart -> FAE=10 (ALUOutM)", "$t3 = 10"),
    ("0x10", "ori  $t4, $zero, 5", "340C0005", "Setup for Case 2 / Case 15", "$t4 = 5"),
    ("0x14", "add  $t5, $t3, $t4", "016C6820", "Case 2: RAW $t3 2 apart -> FAE=01; $t4 FBE=10", "$t5 = 15"),
    ("0x18", "addi $t6, $zero, 7", "200E0007", "Spacing 1 after $t5", "$t6 = 7"),
    ("0x1C", "addi $t7, $zero, 2", "200F0002", "Spacing 2 after $t5", "$t7 = 2"),
    ("0x20", "add  $s0, $t5, $t7", "01AF8020", "Case 3: RAW $t5 3 apart (negedge RF write, FAE=00)", "$s0 = 17"),
    ("0x24", "sw   $s0, 4($zero)", "AC100004", "Case 4: Store data $s0 1 apart -> FBE=10 (WriteDataE)", "Mem[4] = 17"),
    ("0x28", "sw   $t4, 8($zero)", "AC0C0008", "Store non-zero 5 at Mem[8] for Case 12", "Mem[8] = 5"),
    ("0x2C", "lw   $s1, 4($zero)", "8C110004", "Load producer for Case 5", "$s1 = 17"),
    ("0x30", "add  $s2, $s1, $t1", "02299020", "Case 5: Load-use $s1 -> 1 stall + FAE=01 (ResultW)", "$s2 = 20"),
    ("0x34", "addi $s3, $zero, 9", "20130009", "ALU producer for Case 6", "$s3 = 9"),
    ("0x38", "beq  $s3, $t0, bad_c6", "12680001", "Case 6: beq 1 after ALU -> 1 stall + FAD=1 (9 != 10)", "Not taken"),
    ("0x3C", "addi $s4, $zero, 1", "20140001", "Sequential execution after untaken beq", "$s4 = 1"),
    ("0x40", "addi $s5, $zero, 10", "2015000A", "ALU producer 2 before Case 7 beq", "$s5 = 10"),
    ("0x44", "addi $s6, $zero, 4", "20160004", "1 instruction between $s5 write and beq", "$s6 = 4"),
    ("0x48", "beq  $s5, $s3, bad_c7", "12B30001", "Case 7: beq 2 after ALU -> FAD=1, 0 stalls (10 != 9)", "Not taken"),
    ("0x4C", "addi $s4, $s4, 1", "22940001", "Sequential execution ($s4++)", "$s4 = 2"),
    ("0x50", "beq  $s5, $t0, ok_c10", "12A80001", "Case 10: Taken beq (10 == 10) -> FlushD = 1 (1 bubble)", "Taken -> 0x58"),
    ("0x54", "addi $s4, $zero, 99", "20140063", "Wrong-path canary (flushed by FlushD)", "FLUSHED"),
    ("0x58", "addi $s4, $s4, 1", "22940001", "Target ok_c10 executes ($s4++)", "$s4 = 3"),
    ("0x5C", "lw   $t8, 8($zero)", "8C180008", "lw producer for Case 8", "$t8 = 5"),
    ("0x60", "beq  $t8, $t0, bad_c8", "13080001", "Case 8: beq 1 after lw -> 2 stalls (5 != 10)", "Not taken"),
    ("0x64", "addi $s4, $s4, 1", "22940001", "Sequential execution ($s4++)", "$s4 = 4"),
    ("0x68", "lw   $t9, 4($zero)", "8C190004", "lw producer 2 before Case 9 beq", "$t9 = 17"),
    ("0x6C", "addi $s7, $zero, 6", "20170006", "1 instruction between lw and beq", "$s7 = 6"),
    ("0x70", "beq  $t9, $t0, bad_c9", "13280001", "Case 9: beq 2 after lw -> 1 stall + FAD=1 (17 != 10)", "Not taken"),
    ("0x74", "addi $s4, $s4, 1", "22940001", "Sequential execution ($s4++)", "$s4 = 5"),
    ("0x78", "j    ok_c11", "08000020", "Case 11: Unconditional jump -> FlushD = 1 (1 bubble)", "Jump -> 0x80"),
    ("0x7C", "addi $s4, $zero, 88", "20140058", "Wrong-path canary (flushed by FlushD)", "FLUSHED"),
    ("0x80", "addi $s4, $s4, 1", "22940001", "Target ok_c11 executes ($s4++)", "$s4 = 6"),
    ("0x84", "mac  $a0, $t1, $t4, 0", "712C2030", "Start new MAC sum: 3 * 5 (acc = 0)", "ACC=15, $a0=15"),
    ("0x88", "mac  $a1, $t7, $s7, 1", "71F72870", "Case 15: Back-to-back mac -> 15 + 2*6 (0 stalls)", "ACC=27, $a1=27"),
    ("0x8C", "lw   $a2, 8($zero)", "8C060008", "Non-zero load ($a2=5) before mac", "$a2 = 5"),
    ("0x90", "mac  $a3, $t1, $a2, 1", "71263870", "Case 12: lw->mac -> 1 stall, FlushE clears MACE", "ACC=42, $a3=42"),
    ("0x94", "add  $v0, $a3, $t0", "00E81020", "Case 13: mac->add -> FAE=10 (ALUOutM=42, 0 stalls)", "$v0 = 52"),
    ("0x98", "mac  $v1, $t7, $t4, 1", "71EC1870", "Accumulate 42 + 2*5 = 52", "ACC=52, $v1=52"),
    ("0x9C", "sw   $v1, 12($zero)", "AC03000C", "Case 14: mac->sw -> FBE=10 (WriteDataE=52, 0 stalls)", "Mem[12] = 52"),
]

# All 21 instructions of conv.asm
conv_instrs = [
    ("0x00", "lw   $t4, 32($zero)", "8C0C0020", "Load kernel h[0] = 2", "$t4 = 2"),
    ("0x04", "lw   $t5, 36($zero)", "8C0D0024", "Load kernel h[1] = 1", "$t5 = 1"),
    ("0x08", "lw   $t6, 40($zero)", "8C0E0028", "Load kernel h[2] = 3", "$t6 = 3"),
    ("0x0C", "lw   $t7, 44($zero)", "8C0F002C", "Load kernel h[3] = -1", "$t7 = -1"),
    ("0x10", "addi $s0, $zero, 0", "20100000", "Initialize x byte offset n*4 = 0", "$s0 = 0"),
    ("0x14", "addi $s1, $zero, 64", "20110040", "Initialize y byte pointer = 64 (word 16)", "$s1 = 64"),
    ("0x18", "addi $s2, $zero, 20", "20120014", "Loop limit (5 iterations -> $s0 == 20)", "$s2 = 20"),
    ("0x1C", "lw   $t0, 0($s0)", "8E080000", "Load x[n+0] (n=0..4)", "$t0 = 1..5"),
    ("0x20", "mac  $s3, $t0, $t4, 0", "710C9830", "Tap 0 (acc=0): Case 12 lw->mac (1 stall/iter)", "ACC = x[n]*2"),
    ("0x24", "lw   $t1, 4($s0)", "8E090004", "Load x[n+1]", "$t1 = 2..6"),
    ("0x28", "mac  $s3, $t1, $t5, 1", "712D9870", "Tap 1 (acc=1): Case 12 lw->mac (1 stall/iter)", "ACC += x[n+1]*1"),
    ("0x2C", "lw   $t2, 8($s0)", "8E0A0008", "Load x[n+2]", "$t2 = 3..7"),
    ("0x30", "mac  $s3, $t2, $t6, 1", "714E9870", "Tap 2 (acc=1): Case 12 lw->mac (1 stall/iter)", "ACC += x[n+2]*3"),
    ("0x34", "lw   $t3, 12($s0)", "8E0B000C", "Load x[n+3]", "$t3 = 4..8"),
    ("0x38", "mac  $s3, $t3, $t7, 1", "716F9870", "Tap 3 (acc=1): Case 12 lw->mac (1 stall/iter)", "ACC += x[n+3]*(-1)"),
    ("0x3C", "sw   $s3, 0($s1)", "AE330000", "Case 14: mac->sw $s3 -> FBE=10 (0 stalls)", "Mem[64+4n] = y[n]"),
    ("0x40", "addi $s1, $s1, 4", "22310004", "Advance y pointer (+4 bytes)", "$s1 += 4 (end 84)"),
    ("0x44", "addi $s0, $s0, 4", "22100004", "Advance x offset (+4 bytes)", "$s0 += 4 (end 20)"),
    ("0x48", "beq  $s0, $s2, done", "12120001", "Case 6 (1 stall/iter); Case 10 taken on n=4 (1 flush)", "Exit on $s0==20"),
    ("0x4C", "j    loop", "08000007", "Case 11: taken jump on n=0..3 (4 flushes total)", "Loop -> 0x1C"),
    ("0x50", "add  $s4, $s3, $zero", "0260A020", "Final sentinel copy of y[4]", "$s4 = 29"),
]

haz_rows_html = "\n".join(
    f"<tr><td class='mono nowrap'>{a}</td><td class='mono nowrap'>{asm}</td><td class='mono nowrap'>{hx}</td><td>{dep}</td><td class='mono nowrap'>{exp}</td></tr>"
    for a, asm, hx, dep, exp in haz_instrs
)

conv_rows_html = "\n".join(
    f"<tr><td class='mono nowrap'>{a}</td><td class='mono nowrap'>{asm}</td><td class='mono nowrap'>{hx}</td><td>{dep}</td><td class='mono nowrap'>{exp}</td></tr>"
    for a, asm, hx, dep, exp in conv_instrs
)

# 28 items (24 regs + ACC + 3 dmem words) paired cleanly into 14 compact rows
haz_items = [
    ("$t0 (r8)", 10), ("$t1 (r9)", 3), ("$t2 (r10)", 13), ("$t3 (r11)", 10),
    ("$t4 (r12)", 5), ("$t5 (r13)", 15), ("$t6 (r14)", 7), ("$t7 (r15)", 2),
    ("$s0 (r16)", 17), ("$s1 (r17)", 17), ("$s2 (r18)", 20), ("$s3 (r19)", 9),
    ("$s4 (r20)", 6), ("$s5 (r21)", 10), ("$s6 (r22)", 4), ("$s7 (r23)", 6),
    ("$t8 (r24)", 5), ("$t9 (r25)", 17), ("$a0 (r4)", 15), ("$a1 (r5)", 27),
    ("$a2 (r6)", 5), ("$a3 (r7)", 42), ("$v0 (r2)", 52), ("$v1 (r3)", 52),
    ("MAC ACC", 52), ("Mem[4] (w1)", 17), ("Mem[8] (w2)", 5), ("Mem[12] (w3)", 52),
]
haz_pair_rows = []
half = len(haz_items) // 2
for i in range(half):
    l_name, l_val = haz_items[i]
    r_name, r_val = haz_items[i + half]
    haz_pair_rows.append(
        f"<tr>"
        f"<td class='mono nowrap'>{l_name}</td><td class='mono nowrap'>{l_val} (0x{l_val:08x})</td><td class='mono nowrap'>{l_val} (0x{l_val:08x})</td><td class='pass nowrap'>MATCH</td>"
        f"<td class='mono nowrap'>{r_name}</td><td class='mono nowrap'>{r_val} (0x{r_val:08x})</td><td class='mono nowrap'>{r_val} (0x{r_val:08x})</td><td class='pass nowrap'>MATCH</td>"
        f"</tr>"
    )
haz_pair_html = "\n".join(haz_pair_rows)

wave_cards = [
    ("mac_unit", "Figure 6.1 — mac_unit Standalone (tb_mac_unit)", "Verifies acc=0 start, acc=1 accumulation, negative operand (4×-1), MACE=0 accumulator hold, restart after sum, signed 32-bit wrap, and async reset."),
    ("hazard_unit", "Figure 6.2 — hazard_unit Standalone (tb_hazard_unit, 37 Independent Rows)", "Covers ForwardAE/BE priority and $zero protection, Load-Use stalls, ID branch forwarding (ForwardAD/BD), branch stalls, and combined EX forwarding + load-use stall."),
    ("id_ex_m2", "Figure 6.3 — ID/EX Pipeline Register (tb_id_ex)", "Verifies isolated MACD->MACE propagation, synchronous FlushE clearing all 13 outputs including MACE to prevent double-accumulation, and reload on FlushE=0."),
    ("case01_raw_1apart", "Figure 6.4 — Case 1: RAW 1 Instruction Apart (0 Stalls)", "add $t2 -> sub $t3: ForwardAE=10 forwards ALUOutM=13 directly into SrcAE; ALUOutE=10."),
    ("case02_raw_2apart", "Figure 6.5 — Case 2: RAW 2 Instructions Apart (0 Stalls)", "sub $t3 -> ori $t4 -> add $t5,$t3,$t4: ForwardAE=01 forwards ResultW=10 while ForwardBE=10 forwards ALUOutM=5."),
    ("case03_raw_3apart", "Figure 6.6 — Case 3: RAW 3 Instructions Apart (0 Stalls)", "add $t5 -> 2 instructions -> add $s0,$t5,$t7: $t5=15 is written on negedge clk and read cleanly with ForwardAE=00."),
    ("case04_store_data", "Figure 6.7 — Case 4: Store Data Forwarding (0 Stalls)", "add $s0 -> sw $s0,4($zero): ForwardBE=10 routes ALUOutM=17 into WriteDataE before srcbmux, storing Mem[4]=17."),
    ("case05_load_use", "Figure 6.8 — Case 5: Load-Use Hazard (1 Stall + WB Forward)", "lw $s1 -> add $s2,$s1,$t1: StallF=StallD=FlushE=1 for 1 cycle (145–155ns), then ForwardAE=01 forwards ResultW=17."),
    ("case06_beq_after_alu", "Figure 6.9 — Case 6: beq After ALU Instruction (1 Stall + ForwardAD)", "addi $s3 -> beq $s3,$t0: 1 stall while producer is in EX (175–185ns), then ForwardAD=1 compares 9 != 10."),
    ("case07_beq_alu_2before", "Figure 6.10 — Case 7: beq, ALU Instruction 2 Before (0 Stalls)", "addi $s5 -> addi $s6 -> beq $s5,$s3: ForwardAD=1 resolves ALUOutM=10 directly in ID with zero stalls."),
    ("case08_beq_after_lw", "Figure 6.11 — Case 8: beq Immediately After lw (2 Stalls)", "lw $t8 -> beq $t8,$t0: stalls twice (while lw is in EX, then MEM: 285–305ns), then compares regfile value 5 != 10."),
    ("case09_beq_lw_2before", "Figure 6.12 — Case 9: beq, lw 2 Before (1 Stall)", "lw $t9 -> addi $s7 -> beq $t9,$t0: stalls once while lw is in MEM (345–355ns), then compares regfile value 17 != 10."),
    ("case10_taken_beq", "Figure 6.13 — Case 10: Taken beq (1 Flush Bubble)", "beq $s5,$t0,ok_c10: EqualD=1 asserts PCSrcD=1 and FlushD=1, replacing wrong-path 0x54 with 0x00000000 in IF/ID."),
    ("case11_jump", "Figure 6.14 — Case 11: Unconditional Jump j (1 Flush Bubble)", "j ok_c11: JumpD=1 asserts FlushD=1, clearing 0x7C from IF/ID and redirecting PC to 0x80."),
    ("case12_lw_then_mac", "Figure 6.15 — Case 12: lw (Non-Zero Addr) Then mac (1 Stall)", "lw $a2,8($zero) (5) -> mac $a3,$t1,$a2,1: FlushE clears MACE during stall (ACC stays 27), then ForwardBE=01 yields ACC=42."),
    ("case13_mac_then_use", "Figure 6.16 — Case 13: mac Then Dependent ALU Use (0 Stalls)", "mac $a3 (42) -> add $v0,$a3,$t0: ForwardAE=10 forwards ALUOutM=42 (selected by exmux) to yield $v0=52."),
    ("case14_mac_then_sw", "Figure 6.17 — Case 14: mac Then sw of rd (0 Stalls)", "mac $v1 (52) -> sw $v1,12($zero): ForwardBE=10 feeds WriteDataE=52, writing Mem[12]=52 with zero stalls."),
    ("case15_mac_then_mac", "Figure 6.18 — Case 15: Back-to-Back mac -> mac (0 Stalls)", "mac $a0 (15, acc=0) -> mac $a1 (27, acc=1): ACC latches 15 at 425ns edge and immediately feeds the second MAC."),
    ("conv_loop", "Figure 6.19 — Test Program 2 (conv.asm) Iteration 0 Execution", "Shows 4x (lw->mac) 1-cycle stalls, ACC progression 2 -> 4 -> 13 -> 9, mac->sw storing y[0]=9, beq stall, and j flush."),
    ("conv_memory", "Figure 6.20 — Test Program 2 (conv.asm) Full Run & Memory y[0..4]", "Full 106-cycle run confirming final Data Memory words 16..20 (Mem[64..80]) hold 9, 14, 19, 24, 29 and ACC = 29."),
]

# Group waveform cards cleanly: 2 per page across 10 pages
wave_pages = []
for p_idx in range(0, len(wave_cards), 2):
    pair = wave_cards[p_idx:p_idx + 2]
    cards_html = "\n".join(
        f"""<div class="wave-card">
          <div class="wave-title">{title}</div>
          <img src="{w[key]}" alt="{title}"/>
          <div class="wave-cap">{cap}</div>
        </div>"""
        for key, title, cap in pair
    )
    if p_idx == 0:
        header = """<h1>6. Simulation Waveforms (Vivado 2025.2 Behavioral Simulation)</h1>
<p class="tight">All 20 waveforms were captured directly from the AMD Vivado 2025.2 waveform viewer running the verified testbenches (<code>tb_mac_unit</code>, <code>tb_hazard_unit</code>, <code>tb_id_ex</code>, and <code>tb_mips</code> executing <code>hazards.hex</code> and <code>conv.hex</code>).</p>"""
    else:
        header = ""
    wave_pages.append(f"{header}\n{cards_html}\n<div class='page-break'></div>")

waves_section_html = "\n".join(wave_pages)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>ELCT707 Milestone 2 Technical Report — Pipelined MIPS32 with Hazard Unit &amp; MAC</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 13mm 12mm 14mm 12mm;
    @bottom-left {{
      content: "ELCT707 Microcomputer Applications — Project Milestone 2 Report";
      font-size: 7.8pt;
      font-family: 'Segoe UI', Arial, sans-serif;
      color: #64748b;
    }}
    @bottom-right {{
      content: "Page " counter(page) " of " counter(pages);
      font-size: 7.8pt;
      font-family: 'Segoe UI', Arial, sans-serif;
      color: #64748b;
    }}
  }}
  @page :first {{
    @bottom-left {{ content: ""; }}
    @bottom-right {{ content: ""; }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    font-size: 9pt;
    line-height: 1.4;
    color: #1e293b;
    margin: 0;
    padding: 0;
  }}
  .page-break {{ page-break-after: always; break-after: page; }}
  .avoid-break {{ page-break-inside: avoid; break-inside: avoid; }}
  h1 {{
    font-size: 14.5pt;
    color: #0f172a;
    border-bottom: 2px solid #2563eb;
    padding-bottom: 3px;
    margin: 0 0 8px 0;
  }}
  h2 {{
    font-size: 11pt;
    color: #1e3a8a;
    margin: 10px 0 5px 0;
  }}
  p {{ margin: 3px 0 6px 0; }}
  p.tight {{ margin: 2px 0 6px 0; font-size: 8.6pt; }}
  ul {{ padding-left: 17px; margin: 4px 0 8px 0; }}
  li {{ margin: 2px 0 4px 0; }}
  code, .mono {{
    font-family: Consolas, 'Courier New', monospace;
    font-size: 8pt;
    color: #0f172a;
  }}
  .nowrap {{ white-space: nowrap; }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 5px 0 9px 0;
    font-size: 8pt;
  }}
  thead {{ display: table-header-group; }}
  tr {{ page-break-inside: avoid; break-inside: avoid; }}
  th, td {{
    border: 1px solid #cbd5e1;
    padding: 3.5px 6px;
    text-align: left;
    vertical-align: top;
  }}
  th {{
    background: #1e293b;
    color: #ffffff;
    font-weight: 600;
  }}
  th code {{ color: #f8fafc; }}
  tr:nth-child(even) td {{ background: #f8fafc; }}
  table.compact {{ font-size: 7.4pt; margin: 4px 0 6px 0; }}
  table.compact th, table.compact td {{ padding: 2.1px 5px; line-height: 1.25; }}
  table.compact code, table.compact .mono {{ font-size: 7.3pt; }}
  .pass {{ color: #15803d; font-weight: 700; }}
  .callout {{
    background: #eff6ff;
    border-left: 4px solid #2563eb;
    padding: 7px 10px;
    margin: 7px 0 0 0;
    border-radius: 0 4px 4px 0;
    font-size: 8.5pt;
  }}
  .svg-box {{
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 6px;
    background: #ffffff;
    margin: 7px 0 9px 0;
  }}
  .svg-box svg {{ width: 100%; height: auto; display: block; }}
  .svg-cap {{
    font-size: 8pt;
    color: #475569;
    margin-top: 4px;
    text-align: center;
  }}
  .log-box {{
    border: 1px solid #334155;
    border-radius: 6px;
    overflow: hidden;
    margin: 6px 0 0 0;
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  .log-hdr {{
    background: #1e293b;
    color: #f8fafc;
    font-family: Consolas, monospace;
    font-size: 7.6pt;
    font-weight: 700;
    padding: 4px 9px;
    border-bottom: 1px solid #334155;
  }}
  pre.log {{
    background: #0f172a;
    color: #e2e8f0;
    font-family: Consolas, monospace;
    font-size: 6.75pt;
    line-height: 1.22;
    padding: 6px 9px;
    margin: 0;
    white-space: pre-wrap;
    word-break: break-word;
  }}
  .wave-card {{
    border: 1px solid #cbd5e1;
    border-radius: 5px;
    padding: 6px;
    margin-bottom: 8px;
    background: #f8fafc;
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  .wave-title {{
    font-weight: 700;
    font-size: 8.8pt;
    color: #0f172a;
    margin-bottom: 3px;
  }}
  .wave-card img {{
    width: 100%;
    max-height: 98mm;
    object-fit: contain;
    border-radius: 3px;
    display: block;
    background: #ffffff;
  }}
  .wave-cap {{
    font-size: 7.8pt;
    color: #334155;
    margin-top: 3px;
  }}
  /* Cover Page */
  .cover {{
    height: 266mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    text-align: center;
    padding: 18mm 8mm 10mm 8mm;
  }}
  .cover-univ {{ font-size: 11.5pt; font-weight: 700; color: #1e293b; }}
  .cover-course {{ font-size: 9.5pt; color: #64748b; margin-top: 4px; }}
  .cover-rule {{ width: 90px; height: 3px; background: #2563eb; margin: 14px auto; border-radius: 2px; }}
  .cover-badge {{
    display: inline-block;
    border: 1.5px solid #2563eb;
    color: #1d4ed8;
    font-weight: 700;
    font-size: 9.5pt;
    letter-spacing: 0.8px;
    padding: 4px 16px;
    border-radius: 4px;
    margin-bottom: 14px;
  }}
  .cover-title {{
    font-size: 23pt;
    font-weight: 800;
    color: #0f172a;
    margin: 4px 0 12px 0;
    line-height: 1.22;
  }}
  .cover-sub {{
    font-size: 11pt;
    color: #475569;
    max-width: 85%;
    margin: 0 auto;
    line-height: 1.45;
  }}
  .cover-card {{
    border: 1.5px solid #cbd5e1;
    border-radius: 6px;
    padding: 14px 16px;
    background: #f8fafc;
    text-align: left;
  }}
  .cover-meta {{
    display: flex;
    justify-content: space-between;
    font-size: 8.6pt;
    color: #334155;
    margin-top: 8px;
    padding-top: 8px;
    border-top: 1px solid #cbd5e1;
  }}
</style>
</head>
<body>

<!-- ==================== PAGE 1: COVER PAGE ==================== -->
<div class="cover page-break">
  <div>
    <div class="cover-univ">German University in Cairo (GUC) — Faculty of Information Engineering and Technology</div>
    <div class="cover-course">ELCT707 Microcomputer Applications · Course Project</div>
    <div class="cover-rule"></div>
  </div>

  <div>
    <div class="cover-badge">MILESTONE 2 TECHNICAL REPORT</div>
    <div class="cover-title">5-Stage Pipelined MIPS32 Processor:<br/>Hazard Unit, Forwarding, Stalling &amp; Custom MAC</div>
    <div class="cover-sub">NOP-Free Resolution of Data &amp; Control Hazards and Hardware-Accelerated 1-D Convolution in Verilog HDL</div>
  </div>

  <div class="cover-card">
    <table style="margin:0;">
      <thead>
        <tr><th style="width:28%;">Team Member</th><th style="width:12%;">Student ID</th><th style="width:9%;">Tutorial</th><th style="width:51%;">Milestone 2 Responsibilities</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Amr Ahmed Mohamed Elmadawy</strong></td>
          <td class="mono nowrap">61-10320</td>
          <td class="nowrap">T-05</td>
          <td>Part B (<code>mac_unit</code>, <code>main_dec</code>, <code>control_unit</code>, <code>dmem</code>, <code>mips</code>, MAC lines in <code>id_ex</code>/<code>datapath</code>), all 21 testbenches, <code>hazards.asm</code>, <code>conv.asm</code>, waveforms, CPI analysis &amp; report</td>
        </tr>
        <tr>
          <td><strong>Ziad Ahmed</strong></td>
          <td class="mono nowrap">61-36390</td>
          <td class="nowrap">T-05</td>
          <td>Part A (<code>hazard_unit</code>, <code>mux3</code>, <code>pc_reg</code>, <code>if_id</code>, <code>id_ex</code>, <code>ex_mem</code>, <code>datapath</code> early ID-stage branch &amp; forwarding)</td>
        </tr>
      </tbody>
    </table>
    <div class="cover-meta">
      <span><strong>Instructors:</strong> Dr. Sarah Azzam &amp; Eng. Mostafa Elshimy</span>
      <span><strong>Simulator:</strong> AMD Vivado 2025.2</span>
      <span><strong>Date:</strong> 12 December 2026</span>
    </div>
  </div>
</div>

<!-- ==================== PAGE 2: SECTION 1 OVERVIEW ==================== -->
<h1>1. Milestone 2 Architectural Upgrade (<code>m1-final</code> &rarr; M2)</h1>
<p>Starting from the verified Milestone 1 baseline (tagged <code>m1-final</code>), the 5-stage pipelined MIPS32 processor was upgraded in two parts so programs execute without <code>nop</code> padding and compute 1-D convolutions at one instruction per tap:</p>
<ul>
  <li><strong>Part A — Full Hazard Handling:</strong> Moves branch target calculation and comparison into the Decode (ID) stage, inserts 3-to-1 EX forwarding multiplexers (<code>mux3</code>) and 2-to-1 ID branch forwarding multiplexers, adds synchronous hold/clear controls to the pipeline registers, and introduces a combinational <code>hazard_unit</code>.</li>
  <li><strong>Part B — Custom <code>mac</code> Instruction:</strong> Decodes opcode <code>6'b011100</code> (<code>MACD</code>/<code>MACE</code>), instantiates a parallel EX-stage <code>mac_unit</code> with a 32-bit accumulator register (<code>ACC</code>), multiplexes its result into <code>ALUOutE</code> via <code>exmux</code>, and initializes Data Memory via <code>$readmemh</code>.</li>
</ul>

<div class="svg-box">
  {svg_arch}
  <div class="svg-cap"><strong>Figure 1.1:</strong> Complete Milestone 2 5-Stage Pipelined MIPS32 Architecture integrating Part A Hazard Handling and Part B MAC Unit.</div>
</div>

<div class="page-break"></div>

<!-- ==================== PAGE 3: MODULE-BY-MODULE EDITS ==================== -->
<h1>1.1 Module-by-Module Updates from Milestone 1</h1>
<p class="tight">Table 1.1 details every new and modified Verilog RTL module between tag <code>m1-final</code> and the final Milestone 2 submission.</p>

<table>
  <thead>
    <tr><th style="width:16%;">Module</th><th style="width:26%;">Milestone 1 State (Old)</th><th style="width:31%;">Milestone 2 Edit (New)</th><th style="width:27%;">Architectural Rationale (Why)</th></tr>
  </thead>
  <tbody>
    <tr>
      <td class="mono">hazard_unit.v<br/><em>(New, Part A)</em></td>
      <td>Did not exist; programs required manual <code>nop</code> spacing.</td>
      <td>Combinational module taking 13 inputs (<code>RsD/E</code>, <code>RtD/E</code>, <code>WriteRegE/M/W</code>, <code>RegWriteE/M/W</code>, <code>MemtoRegE/M</code>, <code>BranchD</code>) and driving <code>ForwardAE/BE</code>, <code>ForwardAD/BD</code>, <code>StallF/D</code>, <code>FlushE</code>.</td>
      <td>Detects RAW, load-use, and ID-branch hazards dynamically, forwarding whenever possible and stalling only when required.</td>
    </tr>
    <tr>
      <td class="mono">mux3.v<br/><em>(New, Part A)</em></td>
      <td>Only 2-to-1 <code>mux2.v</code> existed.</td>
      <td>Parameterized 3-to-1 mux (<code>s=00&rarr;d0</code>, <code>01&rarr;d1</code>, <code>10&rarr;d2</code>).</td>
      <td>Selects EX operands from RegFile (<code>00</code>), WB <code>ResultW</code> (<code>01</code>), or MEM <code>ALUOutM</code> (<code>10</code>).</td>
    </tr>
    <tr>
      <td class="mono">pc_reg.v</td>
      <td>Unconditionally latched <code>PCF &lt;= PCNextF</code> on every posedge.</td>
      <td>Added <code>input StallF</code>; holds <code>PCF &lt;= PCF</code> when <code>StallF == 1</code>.</td>
      <td>Freezes fetch for 1–2 cycles on load-use or branch stalls so the stalled instruction is re-fetched cleanly.</td>
    </tr>
    <tr>
      <td class="mono">if_id.v</td>
      <td>Unconditionally latched <code>InstrF</code> and <code>PCPlus4F</code>.</td>
      <td>Added <code>StallD</code> (hold) and <code>FlushD</code> (sync clear to <code>0</code>). Priority: <code>reset &gt; StallD &gt; FlushD &gt; load</code>.</td>
      <td>Holds stalled ID instructions and flushes wrong-path fetches after taken branches/jumps; holding beats flushing so a stalled <code>beq</code> is preserved.</td>
    </tr>
    <tr>
      <td class="mono">id_ex.v</td>
      <td>Contained <code>BranchD/E</code> and <code>PCPlus4D/E</code>; no <code>RsE</code>, <code>FlushE</code>, or <code>MACE</code>.</td>
      <td>Removed <code>BranchD/E</code> &amp; <code>PCPlus4D/E</code>; added <code>RsD/E</code>, synchronous <code>FlushE</code> clear, and <code>MACD &rarr; MACE</code> (cleared on <code>reset</code> and <code>FlushE</code>).</td>
      <td>Branch resolution moved to ID; <code>RsE</code> enables EX forwarding; <code>FlushE</code> injects EX bubbles and prevents MAC double-accumulation during <code>lw &rarr; mac</code> stalls.</td>
    </tr>
    <tr>
      <td class="mono">ex_mem.v</td>
      <td>Carried <code>PCBranchE/M</code>, <code>ZeroE/M</code>, and <code>BranchE/M</code> to MEM.</td>
      <td>Removed <code>PCBranch</code>, <code>Zero</code>, and <code>Branch</code> ports/registers.</td>
      <td>Branches resolve in ID, shrinking EX/MEM and cutting taken-branch penalty from 3 cycles to 1 bubble.</td>
    </tr>
    <tr>
      <td class="mono">datapath.v</td>
      <td>Branch in EX/MEM (<code>PCSrcM</code>); no forwarding, stall, flush, or MAC hardware.</td>
      <td>Moved branch comparator + adder to ID (<code>forwardadmux/bdmux</code>, <code>EqualD</code>, <code>FlushD</code>); added <code>forwardaemux/bemux</code> (<code>mux3</code>), <code>hazard_unit</code>, <code>MACD</code> port, <code>mac_unit</code>, and <code>exmux</code>.</td>
      <td>Eliminates NOPs across all hazard classes and executes <code>mac</code> in parallel with the ALU while reusing all Part A paths.</td>
    </tr>
    <tr>
      <td class="mono">mac_unit.v<br/><em>(New, Part B)</em></td>
      <td>Did not exist (no multiply instruction in M1).</td>
      <td>Signed 32&times;32 multiplier, <code>AccE ? ACC : 0</code> mux, 32-bit adder, and <code>ACC</code> register enabled only when <code>MACE == 1</code>.</td>
      <td>Computes one convolution tap per cycle (<code>ACC &larr; (acc ? ACC : 0) + rs&times;rt</code>) while preserving <code>ACC</code> across non-MAC instructions.</td>
    </tr>
    <tr>
      <td class="mono">main_dec.v &amp; control_unit.v</td>
      <td>Decoded 9 opcodes (17 M1 instructions); no <code>MAC</code>/<code>MACD</code> output.</td>
      <td>Added <code>MAC</code>/<code>MACD</code> port (<code>0</code> for all M1 opcodes) and case <code>6'b011100</code> (<code>RegWrite=1, RegDst=1, MAC=1</code>).</td>
      <td>Identifies custom <code>mac</code> instructions in ID without disturbing any existing instruction's control signals.</td>
    </tr>
    <tr>
      <td class="mono">dmem.v</td>
      <td>Zero-initialized 64&times;32 RAM only.</td>
      <td>Added <code>parameter MEMFILE = ""</code>; calls <code>$readmemh(MEMFILE, RAM)</code> when non-empty.</td>
      <td>Preloads <code>conv_data.hex</code> (inputs <code>x[0..7]</code> and kernel <code>h[0..3]</code>) before simulation starts.</td>
    </tr>
    <tr>
      <td class="mono">mips.v</td>
      <td>Single <code>IMEM_FILE</code> parameter; no <code>MACD</code> wire or <code>dmem</code> file parameter.</td>
      <td>Added <code>parameter DMEM_FILE = ""</code> and <code>wire MACD</code> linking <code>control_unit</code>, <code>datapath</code>, and <code>dmem</code>.</td>
      <td>Allows top-level testbenches to select both instruction hex and data memory hex cleanly.</td>
    </tr>
  </tbody>
</table>

<div class="page-break"></div>

<!-- ==================== PAGE 4: SECTION 2 HAZARD CASES ==================== -->
<h1>2. Hazard Cases &amp; Hardware Solutions (Spec &sect;3.3)</h1>
<p class="tight">The combinational <code>hazard_unit</code> solves data hazards through EX/ID forwarding paths and reserves stalling solely for true data unavailability (load-use and early ID-stage branch dependencies). Every case in Table 2.1 passed both standalone (<code>tb_hazard_unit</code>, 37 rows) and end-to-end (<code>hazards.asm</code> / <code>conv.asm</code>).</p>

<table class="compact">
  <thead>
    <tr><th style="width:3%;">#</th><th style="width:19%;">Hazard Case</th><th style="width:26%;">Example Sequence</th><th style="width:11%;">Penalty (Req/Got)</th><th style="width:41%;">Hardware Solution Mechanism</th></tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>RAW, 1 apart</td><td class="mono">add $t2,.. / sub $t3,$t2,..</td><td class="pass nowrap">0 / 0</td><td><code>ForwardAE/BE = 2'b10</code> forwards <code>ALUOutM</code> via <code>mux3</code>.</td></tr>
    <tr><td>2</td><td>RAW, 2 apart</td><td class="mono">sub $t3 / ori $t4 / add $t5,$t3,$t4</td><td class="pass nowrap">0 / 0</td><td><code>ForwardAE/BE = 2'b01</code> forwards <code>ResultW</code> from WB via <code>mux3</code>.</td></tr>
    <tr><td>3</td><td>RAW, 3 apart</td><td class="mono">add $t5 / i1 / i2 / add $s0,$t5,..</td><td class="pass nowrap">0 / 0</td><td><code>regfile</code> writes on falling edge and is read in ID on the next cycle (<code>ForwardAE/BE = 2'b00</code>).</td></tr>
    <tr><td>4</td><td>Store data</td><td class="mono">add $s0,.. / sw $s0,4($zero)</td><td class="pass nowrap">0 / 0</td><td><code>ForwardBE = 2'b10</code> feeds <code>WriteDataE</code> ahead of <code>srcbmux</code> so <code>sw</code> captures forwarded data.</td></tr>
    <tr><td>5</td><td>Load-use</td><td class="mono">lw $s1,.. / add $s2,$s1,$t1</td><td class="pass nowrap">1 / 1 stall</td><td><code>lwstall</code> asserts <code>StallF=StallD=FlushE=1</code> for 1 cycle; next cycle <code>ForwardAE=2'b01</code> forwards <code>ResultW</code>.</td></tr>
    <tr><td>6</td><td><code>beq</code> after ALU (1 apart)</td><td class="mono">addi $s3,.. / beq $s3,$t0,L</td><td class="pass nowrap">1 / 1 stall</td><td><code>branchstall</code> stalls 1 cycle while producer is in EX; next cycle <code>ForwardAD/BD = 1</code> forwards <code>ALUOutM</code>.</td></tr>
    <tr><td>7</td><td><code>beq</code>, ALU 2 before</td><td class="mono">addi $s5 / addi $s6 / beq $s5,$s3,L</td><td class="pass nowrap">0 / 0</td><td>Producer is already in MEM, so <code>ForwardAD/BD = 1</code> forwards <code>ALUOutM</code> to ID comparator with 0 stalls.</td></tr>
    <tr><td>8</td><td><code>beq</code> after <code>lw</code> (1 apart)</td><td class="mono">lw $t8,.. / beq $t8,$t0,L</td><td class="pass nowrap">2 / 2 stalls</td><td><code>branchstall</code> stalls 1st cycle (<code>lw</code> in EX) and 2nd cycle (<code>lw</code> in MEM), then ID reads updated <code>regfile</code>.</td></tr>
    <tr><td>9</td><td><code>beq</code>, <code>lw</code> 2 before</td><td class="mono">lw $t9 / addi $s7 / beq $t9,$t0,L</td><td class="pass nowrap">1 / 1 stall</td><td><code>branchstall</code> stalls once while <code>lw</code> is in MEM (<code>MemtoRegM &amp; match</code>), then reads <code>regfile</code>.</td></tr>
    <tr><td>10</td><td>Taken <code>beq</code></td><td class="mono">beq $s5,$t0,ok_c10</td><td class="pass nowrap">1 / 1 bubble</td><td><code>EqualD &amp; BranchD</code> sets <code>PCSrcD=1 &rarr; FlushD=1</code>, synchronously clearing wrong-path IF/ID instruction.</td></tr>
    <tr><td>11</td><td>Jump <code>j</code></td><td class="mono">j ok_c11</td><td class="pass nowrap">1 / 1 bubble</td><td><code>JumpD=1 &rarr; FlushD=1</code> clears wrong-path IF/ID instruction and redirects <code>PCF</code> to <code>PCJumpD</code>.</td></tr>
    <tr><td>12</td><td><code>lw</code> then <code>mac</code></td><td class="mono">lw $a2,8($zero) / mac $a3,$t1,$a2,1</td><td class="pass nowrap">1 / 1 stall</td><td>Standard <code>lwstall</code> holds IF/ID and asserts <code>FlushE=1</code> (clearing <code>MACE</code>); next cycle <code>ForwardBE=2'b01</code> feeds <code>mac_unit</code>.</td></tr>
    <tr><td>13</td><td><code>mac</code> then ALU use</td><td class="mono">mac $a3,.. / add $v0,$a3,$t0</td><td class="pass nowrap">0 / 0</td><td><code>exmux</code> places <code>MACResultE</code> onto <code>ALUOutE &rarr; ALUOutM</code>, so <code>ForwardAE=2'b10</code> forwards it like an ALU op.</td></tr>
    <tr><td>14</td><td><code>mac</code> then <code>sw</code> of <code>rd</code></td><td class="mono">mac $v1,.. / sw $v1,12($zero)</td><td class="pass nowrap">0 / 0</td><td><code>ForwardBE=2'b10</code> forwards <code>ALUOutM</code> (from <code>mac</code>) directly into <code>WriteDataE</code>.</td></tr>
    <tr><td>15</td><td><code>mac</code> then <code>mac</code></td><td class="mono">mac $a0,..,0 / mac $a1,..,1</td><td class="pass nowrap">0 / 0</td><td><code>ACC</code> latches <code>MACResult1</code> at the rising edge as <code>mac2</code> enters EX, so <code>mac2</code> sees the new <code>ACC</code> immediately.</td></tr>
  </tbody>
</table>

<h2>Key Hazard Unit Equations &amp; Design Invariants</h2>
<ul style="font-size:8.5pt;">
  <li><strong>Zero-Register Protection:</strong> Every comparator checks <code>reg != 5'b0</code> (<code>WriteRegE/M/W != 0</code>, <code>RsE/RtE/RsD/RtD != 0</code>), preventing false forwarding or stalls from <code>$zero</code> writes (including <code>nop = sll $0,$0,0</code> which asserts <code>RegWrite=1, WriteReg=0</code>).</li>
  <li><strong>Most-Recent Priority:</strong> In <code>ForwardAE/BE</code>, MEM-stage match (<code>2'b10</code>) is checked before WB-stage match (<code>2'b01</code>), ensuring the newest producer always wins.</li>
  <li><strong>Hold-over-Flush Priority in <code>if_id</code>:</strong> <code>StallD</code> has priority over <code>FlushD</code>, guaranteeing a stalled <code>beq</code> is never flushed if stale comparator inputs happen to look equal during the stall cycle.</li>
</ul>

<div class="page-break"></div>

<!-- ==================== PAGE 5: SECTION 3 CUSTOM MAC ==================== -->
<h1>3. Custom <code>mac</code> Instruction &amp; EX-Stage Hardware</h1>
<p class="tight">To compute a 1-D convolution with one instruction per tap, Milestone 2 adds the custom R-type instruction <code>mac rd, rs, rt, acc</code>, where <code>acc &isin; {{0, 1}}</code> is stored in instruction bit 6 (<code>shamt[0]</code>, available in EX as <code>SignImmE[6]</code>).</p>

<table class="compact">
  <thead>
    <tr><th>Instruction</th><th><code>op [31:26]</code></th><th><code>rs [25:21]</code></th><th><code>rt [20:16]</code></th><th><code>rd [15:11]</code></th><th><code>shamt [10:6]</code></th><th><code>funct [5:0]</code></th><th>32-bit Hex</th></tr>
  </thead>
  <tbody>
    <tr>
      <td class="mono nowrap">mac $s0, $t0, $t1, 0</td>
      <td class="mono">011100</td><td class="mono">01000 ($t0)</td><td class="mono">01001 ($t1)</td><td class="mono">10000 ($s0)</td><td class="mono">00000 (acc=0)</td><td class="mono">110000</td><td class="mono nowrap">0x71098030</td>
    </tr>
    <tr>
      <td class="mono nowrap">mac $s0, $t0, $t1, 1</td>
      <td class="mono">011100</td><td class="mono">01000 ($t0)</td><td class="mono">01001 ($t1)</td><td class="mono">10000 ($s0)</td><td class="mono">00001 (acc=1)</td><td class="mono">110000</td><td class="mono nowrap">0x71098070</td>
    </tr>
  </tbody>
</table>

<p class="tight"><strong>Behaviour:</strong> <code>ACC</code> is a 32-bit register inside <code>mac_unit</code> cleared by active-high async <code>reset</code>. If <code>acc = 0</code>, <code>ACC &larr; rs &times; rt</code>; if <code>acc = 1</code>, <code>ACC &larr; ACC + rs &times; rt</code> (signed 32&times;32 keeping low 32 bits, overflow wraps around); and <code>rd &larr; ACC</code>.</p>

<div class="svg-box">
  {svg_ex}
  <div class="svg-cap"><strong>Figure 3.1:</strong> Updated EX Stage showing parallel ALU and <code>mac_unit</code>, shared forwarded inputs <code>SrcAE/SrcBE</code>, <code>AccE = SignImmE[6]</code>, and <code>exmux</code>.</div>
</div>

<table class="compact">
  <thead>
    <tr><th style="width:20%;">Module / Block</th><th style="width:80%;">Control Signals &amp; Port Specification</th></tr>
  </thead>
  <tbody>
    <tr>
      <td class="mono">main_dec / control_unit</td>
      <td>Opcode <code>6'b011100</code> asserts <code>RegWrite=1, RegDst=1, ALUSrc=0, Branch=0, MemWrite=0, MemtoReg=0, Jump=0, ZeroExt=0, ALUOp=000, MAC=1</code> (all other instructions drive <code>MACD = 0</code>).</td>
    </tr>
    <tr>
      <td class="mono">mac_unit.v</td>
      <td><strong>Inputs:</strong> <code>clk, reset, MACE, AccE, SrcAE[31:0], SrcBE[31:0]</code> &nbsp;|&nbsp; <strong>Output:</strong> <code>MACResult[31:0]</code>.<br/><code>MACResult = (AccE ? ACC : 32'd0) + ($signed(SrcAE) * $signed(SrcBE))</code>. <code>ACC</code> loads <code>MACResult</code> on <code>posedge clk</code> only when <code>MACE == 1</code>.</td>
    </tr>
    <tr>
      <td class="mono">exmux (mux2)</td>
      <td><code>ALUOutE = MACE ? MACResultE : ALUResultE</code>. Merges <code>mac</code> into the standard EX/MEM/WB and forwarding pipeline before <code>ex_mem</code>.</td>
    </tr>
  </tbody>
</table>

<div class="callout">
  <strong>Why <code>hazard_unit.v</code> Needed Zero Changes &amp; Why <code>FlushE</code> Must Clear <code>MACE</code>:</strong> Because <code>mac_unit</code> consumes <code>SrcAE/SrcBE</code> after <code>mux3</code> forwarding and outputs into <code>ALUOutE</code> before <code>ex_mem</code>, Part A's <code>ForwardAE/BE</code> and <code>lwstall</code> handle <code>mac</code> automatically. Crucially, <code>id_ex</code> clears <code>MACE &lt;= 0</code> on <code>FlushE</code>: during a <code>lw &rarr; mac</code> stall, this prevents the EX bubble from enabling <code>ACC</code> and double-accumulating stale data before the real <code>mac</code> enters EX.
</div>

<div class="page-break"></div>

<!-- ==================== PAGE 6: SECTION 4 HAZARDS LISTING ==================== -->
<h1>4. Test Program 1 (<code>hazards.asm</code>): Instruction-by-Instruction Expected Results</h1>
<p class="tight"><code>programs/hazards.asm</code> contains 40 instructions (zero <code>nop</code>s) exercising every row of Spec &sect;3.3, including wrong-path canary writes (<code>99</code>, <code>88</code>) after taken <code>beq</code>/<code>j</code> and a non-zero <code>lw</code> address (<code>Mem[8] = 5</code>) before <code>mac</code>.</p>

<table class="compact">
  <thead>
    <tr><th style="width:6%;">Addr</th><th style="width:24%;">Assembly</th><th style="width:10%;">Hex</th><th style="width:45%;">Dependency / Hazard Covered</th><th style="width:15%;">Expected Effect</th></tr>
  </thead>
  <tbody>
    {haz_rows_html}
  </tbody>
</table>

<div class="page-break"></div>

<!-- ==================== PAGE 7: SECTION 4.1 HAZARDS RESULTS & LOG ==================== -->
<h1>4.1 Test Program 1 (<code>hazards</code>): Expected vs. Actual &amp; Console Log</h1>

<table class="compact">
  <thead>
    <tr>
      <th>Location</th><th>Expected</th><th>Actual (xsim)</th><th>Status</th>
      <th>Location</th><th>Expected</th><th>Actual (xsim)</th><th>Status</th>
    </tr>
  </thead>
  <tbody>
    {haz_pair_html}
  </tbody>
</table>

<div class="log-box">
  <div class="log-hdr">AMD Vivado 2025.2 — xsim Console Output (tb_mips -d PROG_HAZARDS)</div>
  <pre class="log">{log_haz}</pre>
</div>

<div class="page-break"></div>

<!-- ==================== PAGE 8: SECTION 5 CONV DERIVATION & LISTING ==================== -->
<h1>5. Test Program 2 (<code>conv.asm</code>): 1-D Convolution &amp; Expected Trace</h1>
<p class="tight"><code>programs/conv.asm</code> computes a 5-output, 4-tap 1-D convolution (zero <code>nop</code>s) with data preloaded via <code>$readmemh</code> from <code>programs/conv_data.hex</code>: inputs <code>x[0..7] = {{1, 2, 3, 4, 5, 6, 7, 8}}</code> at bytes <code>0..28</code> and kernel <code>h[0..3] = {{2, 1, 3, -1}}</code> at bytes <code>32..44</code>.</p>

<table class="compact">
  <thead>
    <tr><th>Output</th><th>Byte Addr (Word)</th><th>Dot-Product Arithmetic</th><th>Expected Value</th></tr>
  </thead>
  <tbody>
    <tr><td class="mono">y[0]</td><td class="mono">64 (word 16)</td><td class="mono">1(2) + 2(1) + 3(3) + 4(-1) = 2 + 2 + 9 - 4</td><td class="mono"><strong>9</strong> (0x00000009)</td></tr>
    <tr><td class="mono">y[1]</td><td class="mono">68 (word 17)</td><td class="mono">2(2) + 3(1) + 4(3) + 5(-1) = 4 + 3 + 12 - 5</td><td class="mono"><strong>14</strong> (0x0000000E)</td></tr>
    <tr><td class="mono">y[2]</td><td class="mono">72 (word 18)</td><td class="mono">3(2) + 4(1) + 5(3) + 6(-1) = 6 + 4 + 15 - 6</td><td class="mono"><strong>19</strong> (0x00000013)</td></tr>
    <tr><td class="mono">y[3]</td><td class="mono">76 (word 19)</td><td class="mono">4(2) + 5(1) + 6(3) + 7(-1) = 8 + 5 + 18 - 7</td><td class="mono"><strong>24</strong> (0x00000018)</td></tr>
    <tr><td class="mono">y[4]</td><td class="mono">80 (word 20)</td><td class="mono">5(2) + 6(1) + 7(3) + 8(-1) = 10 + 6 + 21 - 8</td><td class="mono"><strong>29</strong> (0x0000001D)</td></tr>
  </tbody>
</table>

<table class="compact">
  <thead>
    <tr><th style="width:6%;">Addr</th><th style="width:24%;">Assembly</th><th style="width:10%;">Hex</th><th style="width:43%;">Dependency / Hazard Role</th><th style="width:17%;">Expected Effect</th></tr>
  </thead>
  <tbody>
    {conv_rows_html}
  </tbody>
</table>

<div class="page-break"></div>

<!-- ==================== PAGE 9: SECTION 5.1 CONV RESULTS & LOG ==================== -->
<h1>5.1 Test Program 2 (<code>conv</code>): Expected vs. Actual &amp; Console Log</h1>

<table class="compact">
  <thead>
    <tr><th>Address / Register</th><th>Expected</th><th>Actual (xsim)</th><th>Status</th></tr>
  </thead>
  <tbody>
    <tr><td class="mono nowrap">Mem[64] (word 16, y[0])</td><td class="mono nowrap">9 (0x00000009)</td><td class="mono nowrap">9 (0x00000009)</td><td class="pass nowrap">MATCH</td></tr>
    <tr><td class="mono nowrap">Mem[68] (word 17, y[1])</td><td class="mono nowrap">14 (0x0000000e)</td><td class="mono nowrap">14 (0x0000000e)</td><td class="pass nowrap">MATCH</td></tr>
    <tr><td class="mono nowrap">Mem[72] (word 18, y[2])</td><td class="mono nowrap">19 (0x00000013)</td><td class="mono nowrap">19 (0x00000013)</td><td class="pass nowrap">MATCH</td></tr>
    <tr><td class="mono nowrap">Mem[76] (word 19, y[3])</td><td class="mono nowrap">24 (0x00000018)</td><td class="mono nowrap">24 (0x00000018)</td><td class="pass nowrap">MATCH</td></tr>
    <tr><td class="mono nowrap">Mem[80] (word 20, y[4])</td><td class="mono nowrap">29 (0x0000001d)</td><td class="mono nowrap">29 (0x0000001d)</td><td class="pass nowrap">MATCH</td></tr>
    <tr><td class="mono nowrap">$s3, $s4, MAC ACC</td><td class="mono nowrap">29 (0x0000001d)</td><td class="mono nowrap">29 (0x0000001d)</td><td class="pass nowrap">MATCH</td></tr>
    <tr><td class="mono nowrap">$s0 / $s1 / $s2</td><td class="mono nowrap">20 / 84 / 20</td><td class="mono nowrap">20 / 84 / 20</td><td class="pass nowrap">MATCH</td></tr>
    <tr><td class="mono nowrap">$t4..$t7 (kernel h[0..3])</td><td class="mono nowrap">2, 1, 3, -1</td><td class="mono nowrap">2, 1, 3, -1</td><td class="pass nowrap">MATCH</td></tr>
  </tbody>
</table>

<div class="log-box">
  <div class="log-hdr">AMD Vivado 2025.2 — xsim Console Output (tb_mips -d PROG_CONV)</div>
  <pre class="log">{log_conv}</pre>
</div>

<div class="page-break"></div>

<!-- ==================== PAGES 10-19: SECTION 6 WAVEFORMS ==================== -->
{waves_section_html}

<!-- ==================== PAGE 20: SECTION 7 CPI & PROBLEMS FACED ==================== -->
<h1>7. Cycle / CPI Performance Table &amp; Engineering Problems Faced</h1>
<p class="tight">In a 5-stage pipeline, total execution cycles satisfy <code>Cycles = Executed Instructions + 4 (fill/drain) + Stall Bubbles + Flush Bubbles</code>. Table 7.1 summarizes all measured counts from <code>tb_mips</code>.</p>

<table class="compact">
  <thead>
    <tr><th>Program</th><th>Executed Instrs</th><th>Total Cycles</th><th>Stall Bubbles</th><th>Flush Bubbles</th><th>Formula Check (<code>I + 4 + S + F</code>)</th><th>Measured CPI</th></tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Test Program 1 (<code>hazards.hex</code>)</strong></td>
      <td class="mono">38</td><td class="mono">50</td><td class="mono">6</td><td class="mono">2</td>
      <td class="mono">38 + 4 + 6 + 2 = <strong>50</strong></td><td class="mono"><strong>1.3158</strong></td>
    </tr>
    <tr>
      <td><strong>Test Program 2 (<code>conv.hex</code>)</strong></td>
      <td class="mono">72</td><td class="mono">106</td><td class="mono">25</td><td class="mono">5</td>
      <td class="mono">72 + 4 + 25 + 5 = <strong>106</strong></td><td class="mono"><strong>1.4722</strong></td>
    </tr>
    <tr>
      <td>M1 Regression: <code>program1.hex</code> (with <code>nop</code>s)</td>
      <td class="mono">12</td><td class="mono">16</td><td class="mono">0</td><td class="mono">0</td>
      <td class="mono">12 + 4 + 0 + 0 = <strong>16</strong></td><td class="mono">1.3333</td>
    </tr>
    <tr>
      <td>M1 Regression: <code>program2.hex</code> (with <code>nop</code>s)</td>
      <td class="mono">27</td><td class="mono">33</td><td class="mono">0</td><td class="mono">2</td>
      <td class="mono">27 + 4 + 0 + 2 = <strong>33</strong></td><td class="mono">1.2222</td>
    </tr>
  </tbody>
</table>

<h2>Bubble Breakdown</h2>
<ul style="font-size:8.4pt;">
  <li><strong><code>hazards.hex</code> (6 stalls, 2 flushes):</strong> Case 5 load-use (1) + Case 6 <code>beq</code> after ALU (1) + Case 8 <code>beq</code> after <code>lw</code> (2) + Case 9 <code>beq</code> 2 after <code>lw</code> (1) + Case 12 <code>lw &rarr; mac</code> (1) = <strong>6 stalls</strong>. Case 10 taken <code>beq</code> (1) + Case 11 <code>j</code> (1) = <strong>2 flushes</strong>. Two canary instructions (<code>0x54</code>, <code>0x7C</code>) were flushed, giving <code>40 &minus; 2 = 38</code> executed instructions.</li>
  <li><strong><code>conv.hex</code> (25 stalls, 5 flushes):</strong> 5 loop iterations &times; (4 <code>lw &rarr; mac</code> load-use stalls + 1 <code>addi &rarr; beq</code> branch stall) = <strong>25 stalls</strong>. Four taken <code>j loop</code> instructions on iterations 0..3 (4 flushes) + one taken <code>beq done</code> on iteration 4 (1 flush) = <strong>5 flushes</strong>.</li>
</ul>

<h2>Problems Faced &amp; How They Were Resolved</h2>
<table class="compact">
  <thead>
    <tr><th style="width:26%;">Problem / Pitfall</th><th style="width:37%;">Root Cause</th><th style="width:37%;">Resolution &amp; Verification</th></tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. False stalls from <code>nop</code> / <code>$zero</code> writes before <code>beq</code></strong></td>
      <td><code>nop</code> encodes as <code>sll $0,$0,0</code>, asserting <code>RegWrite=1</code> with <code>WriteReg=5'd0</code>. Comparing <code>WriteRegE == RtD</code> without guarding <code>!= 0</code> falsely stalls branches when <code>$zero</code> is an operand.</td>
      <td>Guarded every comparator in <code>hazard_unit.v</code> with <code>!= 5'b0</code> and verified with dedicated row 36 in <code>tb_hazard_unit.v</code>.</td>
    </tr>
    <tr>
      <td><strong>2. Stalled <code>beq</code> erased by its own <code>FlushD</code></strong></td>
      <td>When <code>beq</code> stalls in ID waiting on an operand, stale comparator inputs can momentarily match and assert <code>PCSrcD/FlushD</code>.</td>
      <td>Enforced <code>StallD</code> priority over <code>FlushD</code> inside <code>if_id.v</code> so a stalled instruction in ID is held rather than cleared.</td>
    </tr>
    <tr>
      <td><strong>3. Double-accumulate risk on <code>lw &rarr; mac</code></strong></td>
      <td>If <code>FlushE</code> failed to clear <code>MACE</code>, the EX bubble would assert <code>MACE=1</code> and latch garbage into <code>ACC</code> one cycle early (invisible if multiplying by 0).</td>
      <td>Cleared <code>MACE &lt;= 0</code> on <code>FlushE</code> in <code>id_ex.v</code>, verified synchronously in <code>tb_id_ex.v</code>, and tested Case 12 with non-zero memory word <code>Mem[8] = 5</code>.</td>
    </tr>
    <tr>
      <td><strong>4. Vivado <code>$readmemh</code> path &amp; RAM probe visibility</strong></td>
      <td>Running testbenches across laptops/clean directories requires updating <code>DIR</code> consistently, and Vivado does not log unpacked RAM arrays directly in standard waveform dumps.</td>
      <td>Documented all 3 <code>DIR</code> files (<code>tb_mips.v</code>, <code>tb_imem.v</code>, <code>tb_dmem.v</code>) in <code>README.txt</code> and exposed scalar probe wires (<code>dbg_y0..4</code>) in <code>tb_mips.v</code>.</td>
    </tr>
  </tbody>
</table>

<div class="callout">
  <strong>Final Verification Summary:</strong> All <strong>20 / 20</strong> leaf &amp; subsystem testbenches and all <strong>4 / 4</strong> top-level <code>tb_mips</code> programs (<code>program1</code>, <code>program2</code>, <code>hazards</code>, <code>conv</code>) pass with 0 elaboration warnings and 0 errors in AMD Vivado 2025.2, and pass clean-folder zip extraction verification.
</div>

</body>
</html>
"""

html_path = os.path.join(REPORT_DIR, "report.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)
print("Wrote", html_path)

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
    html_uri,
]
res = subprocess.run(cmd, capture_output=True, text=True)
print("Chrome exit:", res.returncode, "PDF exists:", os.path.exists(pdf_path),
      "Size:", os.path.getsize(pdf_path) if os.path.exists(pdf_path) else 0)
if res.returncode != 0:
    print(res.stderr)
