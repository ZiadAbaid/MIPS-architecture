import os

svg_content = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 820" width="100%" height="100%" style="background:#ffffff; font-family:'Segoe UI', Arial, sans-serif;">
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#1e293b"/>
    </marker>
    <marker id="arrow-add" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#d97706"/>
    </marker>
    <marker id="arrow-blue" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#2563eb"/>
    </marker>
    <marker id="arrow-ctrl" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#7c3aed"/>
    </marker>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="1" dy="2" stdDeviation="2" flood-opacity="0.12"/>
    </filter>
  </defs>

  <!-- Title & Legend Header -->
  <rect x="20" y="15" width="1240" height="60" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>
  <text x="40" y="42" font-size="18" font-weight="700" fill="#0f172a">MIPS32 5-Stage Pipelined Architecture (Milestone 1)</text>
  <text x="40" y="60" font-size="12" fill="#64748b">Datapath &amp; Control Interconnect with Milestone 1 Architectural Additions Highlighted</text>

  <!-- Legend Badges -->
  <rect x="760" y="28" width="18" height="18" rx="4" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
  <text x="785" y="42" font-size="12" font-weight="600" fill="#92400e">Architectural Addition (1 to 4)</text>

  <rect x="990" y="28" width="18" height="18" rx="4" fill="#ede9fe" stroke="#7c3aed" stroke-width="1.5"/>
  <text x="1015" y="42" font-size="12" font-weight="600" fill="#5b21b6">Control Signals</text>

  <rect x="1135" y="28" width="18" height="18" rx="4" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="1160" y="42" font-size="12" font-weight="600" fill="#1e40af">Data Path</text>

  <!-- Stage Background Zones -->
  <!-- IF -->
  <rect x="30" y="90" width="190" height="710" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4,4"/>
  <text x="125" y="112" font-size="14" font-weight="700" fill="#334155" text-anchor="middle">1. FETCH (IF)</text>

  <!-- ID -->
  <rect x="260" y="90" width="220" height="710" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4,4"/>
  <text x="370" y="112" font-size="14" font-weight="700" fill="#334155" text-anchor="middle">2. DECODE (ID)</text>

  <!-- EX -->
  <rect x="520" y="90" width="220" height="710" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4,4"/>
  <text x="630" y="112" font-size="14" font-weight="700" fill="#334155" text-anchor="middle">3. EXECUTE (EX)</text>

  <!-- MEM -->
  <rect x="780" y="90" width="190" height="710" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4,4"/>
  <text x="875" y="112" font-size="14" font-weight="700" fill="#334155" text-anchor="middle">4. MEMORY (MEM)</text>

  <!-- WB -->
  <rect x="1010" y="90" width="240" height="710" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4,4"/>
  <text x="1130" y="112" font-size="14" font-weight="700" fill="#334155" text-anchor="middle">5. WRITEBACK (WB)</text>

  <!-- ==================== PIPELINE REGISTERS ==================== -->
  <!-- IF/ID -->
  <rect x="225" y="130" width="30" height="650" rx="4" fill="#334155" filter="url(#shadow)"/>
  <text x="240" y="460" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle" transform="rotate(-90 240 460)">IF / ID</text>

  <!-- ID/EX -->
  <rect x="485" y="130" width="30" height="650" rx="4" fill="#334155" filter="url(#shadow)"/>
  <text x="500" y="460" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle" transform="rotate(-90 500 460)">ID / EX</text>

  <!-- EX/MEM -->
  <rect x="745" y="130" width="30" height="650" rx="4" fill="#334155" filter="url(#shadow)"/>
  <text x="760" y="460" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle" transform="rotate(-90 760 460)">EX / MEM</text>

  <!-- MEM/WB -->
  <rect x="975" y="130" width="30" height="650" rx="4" fill="#334155" filter="url(#shadow)"/>
  <text x="990" y="460" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle" transform="rotate(-90 990 460)">MEM / WB</text>

  <!-- ==================== STAGE 1: FETCH (IF) ==================== -->
  <!-- Next PC Mux (PC Mux with Priority: JumpD > PCSrcM > PCPlus4F) -->
  <!-- Highlight Addition 4: Next-PC Mux accepts PCJumpD -->
  <polygon points="50,280 75,300 75,390 50,410" fill="#fef3c7" stroke="#d97706" stroke-width="2.5" filter="url(#shadow)"/>
  <text x="62" y="340" font-size="10" font-weight="700" fill="#92400e" text-anchor="middle" transform="rotate(-90 62 340)">PC MUX</text>
  <text x="66" y="308" font-size="9" fill="#92400e">d2</text>
  <text x="66" y="348" font-size="9" fill="#92400e">d1</text>
  <text x="66" y="388" font-size="9" fill="#92400e">d0</text>

  <!-- Addition 4 Badge Callout -->
  <rect x="35" y="240" width="85" height="24" rx="4" fill="#d97706" stroke="#b45309" stroke-width="1"/>
  <text x="77" y="256" font-size="9" font-weight="700" fill="#ffffff" text-anchor="middle">ADD 4: Jump Mux</text>

  <!-- PC Register -->
  <rect x="95" y="325" width="40" height="60" rx="4" fill="#ffffff" stroke="#0f172a" stroke-width="2" filter="url(#shadow)"/>
  <text x="115" y="355" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">PC</text>
  <text x="115" y="372" font-size="9" fill="#64748b" text-anchor="middle">pc_reg</text>

  <!-- PC + 4 Adder -->
  <polygon points="120,180 155,195 155,235 120,250 120,225 130,215 120,205" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
  <text x="140" y="219" font-size="12" font-weight="700" fill="#1e40af" text-anchor="middle">+</text>
  <text x="105" y="195" font-size="9" fill="#64748b">4</text>
  <line x1="110" y1="195" x2="120" y2="195" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- Instruction Memory (imem) -->
  <rect x="150" y="320" width="65" height="90" rx="4" fill="#eff6ff" stroke="#2563eb" stroke-width="2" filter="url(#shadow)"/>
  <text x="182" y="355" font-size="11" font-weight="700" fill="#1e40af" text-anchor="middle">Instruction</text>
  <text x="182" y="370" font-size="11" font-weight="700" fill="#1e40af" text-anchor="middle">Memory</text>
  <text x="182" y="390" font-size="9" fill="#64748b" text-anchor="middle">imem (64w)</text>
  <text x="156" y="340" font-size="8" fill="#475569">A</text>
  <text x="202" y="365" font-size="8" fill="#475569" text-anchor="end">RD</text>

  <!-- IF Connections -->
  <!-- NextPC to PC -->
  <line x1="75" y1="355" x2="95" y2="355" stroke="#1e293b" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="82" y="350" font-size="8" fill="#475569">PCNextF</text>

  <!-- PC to imem & Adder -->
  <line x1="135" y1="355" x2="150" y2="355" stroke="#1e293b" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="142" y="350" font-size="8" fill="#475569">PCF</text>
  <line x1="140" y1="355" x2="140" y2="270" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="140" y1="270" x2="105" y2="270" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="105" y1="270" x2="105" y2="235" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="105" y1="235" x2="120" y2="235" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- Adder to IF/ID and PC Mux d0 -->
  <line x1="155" y1="215" x2="225" y2="215" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="185" y="210" font-size="9" font-weight="600" fill="#1e40af">PCPlus4F</text>
  <!-- feedback to d0 -->
  <line x1="170" y1="215" x2="170" y2="160" stroke="#2563eb" stroke-width="1.5"/>
  <line x1="170" y1="160" x2="35" y2="160" stroke="#2563eb" stroke-width="1.5"/>
  <line x1="35" y1="160" x2="35" y2="390" stroke="#2563eb" stroke-width="1.5"/>
  <line x1="35" y1="390" x2="50" y2="390" stroke="#2563eb" stroke-width="1.5" marker-end="url(#arrow-blue)"/>

  <!-- imem to IF/ID -->
  <line x1="215" y1="365" x2="225" y2="365" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="218" y="360" font-size="9" font-weight="600" fill="#1e40af">InstrF</text>

  <!-- ==================== STAGE 2: DECODE (ID) ==================== -->
  <!-- Control Unit -->
  <rect x="295" y="140" width="150" height="110" rx="6" fill="#f5f3ff" stroke="#7c3aed" stroke-width="2" filter="url(#shadow)"/>
  <text x="370" y="162" font-size="12" font-weight="700" fill="#5b21b6" text-anchor="middle">Control Unit</text>
  <text x="370" y="177" font-size="9" fill="#64748b" text-anchor="middle">main_dec + alu_dec</text>

  <!-- Sub-labels inside CU -->
  <text x="300" y="195" font-size="8" fill="#475569">Op[5:0]</text>
  <text x="300" y="215" font-size="8" fill="#475569">Funct[5:0]</text>
  <text x="440" y="192" font-size="8" fill="#7c3aed" text-anchor="end">RegWriteD, MemtoRegD, MemWriteD</text>
  <text x="440" y="206" font-size="8" fill="#7c3aed" text-anchor="end">BranchD, ALUSrcD, RegDstD</text>
  <text x="440" y="222" font-size="8" font-weight="700" fill="#d97706" text-anchor="end">ALUControlD[3:0], ZeroExtD, JumpD</text>

  <!-- Register File (regfile) -->
  <rect x="330" y="290" width="115" height="175" rx="4" fill="#eff6ff" stroke="#2563eb" stroke-width="2" filter="url(#shadow)"/>
  <text x="387" y="315" font-size="12" font-weight="700" fill="#1e40af" text-anchor="middle">Register File</text>
  <text x="387" y="330" font-size="9" fill="#64748b" text-anchor="middle">regfile (32x32)</text>
  <text x="387" y="343" font-size="8" fill="#dc2626" text-anchor="middle">negedge write / async read</text>

  <text x="336" y="365" font-size="9" fill="#475569">A1 (rs)</text>
  <text x="336" y="395" font-size="9" fill="#475569">A2 (rt)</text>
  <text x="336" y="425" font-size="9" fill="#475569">A3 (wreg)</text>
  <text x="336" y="450" font-size="9" fill="#475569">WD3</text>
  <text x="375" y="460" font-size="8" fill="#7c3aed">WE3</text>

  <text x="438" y="375" font-size="9" fill="#1e40af" text-anchor="end">RD1</text>
  <text x="438" y="415" font-size="9" fill="#1e40af" text-anchor="end">RD2</text>

  <!-- Sign / Zero Extension Block (Addition 3 Highlight) -->
  <rect x="330" y="500" width="105" height="75" rx="4" fill="#fef3c7" stroke="#d97706" stroke-width="2.5" filter="url(#shadow)"/>
  <text x="382" y="525" font-size="11" font-weight="700" fill="#92400e" text-anchor="middle">Sign / Zero</text>
  <text x="382" y="540" font-size="11" font-weight="700" fill="#92400e" text-anchor="middle">Extend</text>
  <text x="382" y="555" font-size="8" fill="#64748b" text-anchor="middle">signext.v</text>
  <text x="336" y="565" font-size="8" fill="#475569">a[15:0]</text>
  <text x="428" y="565" font-size="8" fill="#92400e" text-anchor="end">y[31:0]</text>
  <text x="382" y="513" font-size="8" font-weight="700" fill="#d97706" text-anchor="middle">ZeroExtD</text>

  <!-- Addition 3 Badge Callout -->
  <rect x="268" y="578" width="95" height="20" rx="3" fill="#d97706" stroke="#b45309" stroke-width="1"/>
  <text x="315" y="592" font-size="8" font-weight="700" fill="#ffffff" text-anchor="middle">ADD 3: ZeroExtD</text>

  <!-- Jump Target Concatenation Logic (Addition 4) -->
  <rect x="300" y="660" width="145" height="40" rx="4" fill="#fef3c7" stroke="#d97706" stroke-width="2" filter="url(#shadow)"/>
  <text x="372" y="678" font-size="9" font-weight="700" fill="#92400e" text-anchor="middle">{PCPlus4D[31:28],</text>
  <text x="372" y="692" font-size="9" font-weight="700" fill="#92400e" text-anchor="middle">InstrD[25:0], 2'b00}</text>

  <!-- Addition 4 PCJumpD Route back to IF Mux -->
  <line x1="300" y1="680" x2="25" y2="680" stroke="#d97706" stroke-width="2"/>
  <line x1="25" y1="680" x2="25" y2="310" stroke="#d97706" stroke-width="2"/>
  <line x1="25" y1="310" x2="50" y2="310" stroke="#d97706" stroke-width="2" marker-end="url(#arrow-add)"/>
  <text x="30" y="670" font-size="9" font-weight="700" fill="#d97706">PCJumpD</text>

  <!-- JumpD control signal to Mux select -->
  <line x1="445" y1="230" x2="465" y2="230" stroke="#d97706" stroke-width="2"/>
  <line x1="465" y1="230" x2="465" y2="130" stroke="#d97706" stroke-width="2"/>
  <line x1="465" y1="130" x2="62" y2="130" stroke="#d97706" stroke-width="2"/>
  <line x1="62" y1="130" x2="62" y2="280" stroke="#d97706" stroke-width="2" marker-end="url(#arrow-add)"/>
  <text x="235" y="125" font-size="9" font-weight="700" fill="#d97706">JumpD</text>

  <!-- IF/ID Unbundling in ID -->
  <!-- InstrD fields -->
  <line x1="255" y1="365" x2="275" y2="365" stroke="#2563eb" stroke-width="2"/>
  <text x="270" y="358" font-size="9" font-weight="600" fill="#1e40af">InstrD[31:0]</text>

  <!-- InstrD[31:26] to CU Op -->
  <line x1="275" y1="365" x2="275" y2="195" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="275" y1="195" x2="295" y2="195" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- InstrD[5:0] to CU Funct -->
  <line x1="280" y1="365" x2="280" y2="215" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="280" y1="215" x2="295" y2="215" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- InstrD[25:21] to Regfile A1 (rs) -->
  <line x1="285" y1="365" x2="330" y2="365" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- InstrD[20:16] to Regfile A2 (rt) and ID/EX RtD -->
  <line x1="285" y1="395" x2="330" y2="395" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="310" y1="395" x2="310" y2="475" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="310" y1="475" x2="485" y2="475" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="450" y="470" font-size="8" fill="#475569">RtD[4:0]</text>

  <!-- InstrD[15:11] to ID/EX RdD -->
  <line x1="285" y1="485" x2="485" y2="485" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="450" y="495" font-size="8" fill="#475569">RdD[4:0]</text>

  <!-- InstrD[15:0] to signext a -->
  <line x1="280" y1="365" x2="280" y2="550" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="280" y1="550" x2="330" y2="550" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- InstrD[25:0] to Jump Target Logic -->
  <line x1="275" y1="365" x2="275" y2="675" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="275" y1="675" x2="300" y2="675" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- PCPlus4D to Jump Logic and ID/EX -->
  <line x1="255" y1="215" x2="265" y2="215" stroke="#2563eb" stroke-width="2"/>
  <text x="268" y="210" font-size="8" fill="#1e40af">PCPlus4D</text>
  <line x1="265" y1="215" x2="265" y2="630" stroke="#2563eb" stroke-width="1.5"/>
  <line x1="265" y1="630" x2="485" y2="630" stroke="#2563eb" stroke-width="1.5" marker-end="url(#arrow-blue)"/>
  <text x="440" y="625" font-size="8" fill="#1e40af">PCPlus4D</text>
  <!-- to jump logic -->
  <line x1="265" y1="630" x2="265" y2="690" stroke="#2563eb" stroke-width="1.5"/>
  <line x1="265" y1="690" x2="300" y2="690" stroke="#2563eb" stroke-width="1.5" marker-end="url(#arrow-blue)"/>

  <!-- ZeroExtD from CU to signext -->
  <line x1="410" y1="250" x2="410" y2="500" stroke="#d97706" stroke-width="2" marker-end="url(#arrow-add)"/>

  <!-- Regfile RD1, RD2 to ID/EX -->
  <line x1="445" y1="375" x2="485" y2="375" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="455" y="370" font-size="8" fill="#1e40af">RD1D</text>
  <line x1="445" y1="415" x2="485" y2="415" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="455" y="410" font-size="8" fill="#1e40af">RD2D</text>

  <!-- signext y to ID/EX -->
  <line x1="435" y1="540" x2="485" y2="540" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="445" y="535" font-size="8" fill="#1e40af">SignImmD</text>

  <!-- Control Signals from CU to ID/EX -->
  <line x1="445" y1="180" x2="485" y2="180" stroke="#7c3aed" stroke-width="2" marker-end="url(#arrow-ctrl)"/>
  <text x="450" y="175" font-size="8" fill="#7c3aed">ControlD</text>

  <!-- ==================== STAGE 3: EXECUTE (EX) ==================== -->
  <!-- ALU SrcB Mux -->
  <polygon points="560,390 580,405 580,455 560,470" fill="#ffffff" stroke="#2563eb" stroke-width="2" filter="url(#shadow)"/>
  <text x="568" y="420" font-size="8" fill="#475569">0</text>
  <text x="568" y="450" font-size="8" fill="#475569">1</text>
  <text x="570" y="390" font-size="8" fill="#7c3aed">ALUSrcE</text>

  <!-- ALU Core (Addition 1: 4-bit ALUControl & Addition 2: shamt) -->
  <polygon points="615,330 670,360 670,430 615,460 615,415 630,395 615,375" fill="#eff6ff" stroke="#2563eb" stroke-width="2.5" filter="url(#shadow)"/>
  <text x="645" y="395" font-size="13" font-weight="700" fill="#1e40af" text-anchor="middle">ALU</text>
  <text x="645" y="410" font-size="8" fill="#64748b" text-anchor="middle">alu.v</text>
  <text x="620" y="355" font-size="8" fill="#475569">SrcA</text>
  <text x="620" y="445" font-size="8" fill="#475569">SrcB</text>
  <text x="665" y="375" font-size="8" fill="#1e40af" text-anchor="end">ALUOut</text>
  <text x="665" y="420" font-size="8" fill="#1e40af" text-anchor="end">Zero</text>

  <!-- Addition 1 Callout Badge: 4-bit ALUControl -->
  <rect x="600" y="270" width="105" height="22" rx="3" fill="#d97706" stroke="#b45309" stroke-width="1"/>
  <text x="652" y="285" font-size="8" font-weight="700" fill="#ffffff" text-anchor="middle">ADD 1: ALUControl[3:0]</text>
  <line x1="652" y1="292" x2="652" y2="350" stroke="#d97706" stroke-width="2" marker-end="url(#arrow-add)"/>

  <!-- Addition 2 Callout Badge: shamt routing -->
  <rect x="525" y="335" width="85" height="22" rx="3" fill="#d97706" stroke="#b45309" stroke-width="1"/>
  <text x="567" y="350" font-size="8" font-weight="700" fill="#ffffff" text-anchor="middle">ADD 2: shamt[4:0]</text>
  <line x1="567" y1="357" x2="630" y2="380" stroke="#d97706" stroke-width="2" marker-end="url(#arrow-add)"/>

  <!-- Branch Target Adder & sl2 -->
  <rect x="550" y="550" width="35" height="35" rx="3" fill="#ffffff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="567" y="572" font-size="10" font-weight="700" fill="#1e40af" text-anchor="middle">&lt;&lt; 2</text>
  <polygon points="615,550 645,565 645,605 615,620 615,595 625,585 615,575" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="632" y="590" font-size="11" font-weight="700" fill="#1e40af" text-anchor="middle">+</text>

  <!-- RegDst Mux -->
  <polygon points="600,670 620,680 620,720 600,730" fill="#ffffff" stroke="#2563eb" stroke-width="1.5" filter="url(#shadow)"/>
  <text x="607" y="692" font-size="8" fill="#475569">0</text>
  <text x="607" y="718" font-size="8" fill="#475569">1</text>
  <text x="610" y="665" font-size="8" fill="#7c3aed">RegDstE</text>

  <!-- EX Connections -->
  <!-- RD1E to SrcAE -->
  <line x1="515" y1="365" x2="615" y2="365" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="530" y="360" font-size="8" fill="#1e40af">RD1E</text>

  <!-- RD2E to Mux d0 and WriteDataE -->
  <line x1="515" y1="415" x2="560" y2="415" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="525" y="410" font-size="8" fill="#1e40af">RD2E</text>
  <!-- WriteDataE directly to EX/MEM -->
  <line x1="540" y1="415" x2="540" y2="505" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="540" y1="505" x2="745" y2="505" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="680" y="500" font-size="8" fill="#475569">WriteDataE</text>

  <!-- SignImmE to Mux d1, sl2, and shamt -->
  <line x1="515" y1="540" x2="540" y2="540" stroke="#2563eb" stroke-width="2"/>
  <line x1="540" y1="540" x2="540" y2="450" stroke="#2563eb" stroke-width="1.5"/>
  <line x1="540" y1="450" x2="560" y2="450" stroke="#2563eb" stroke-width="1.5" marker-end="url(#arrow-blue)"/>
  <text x="545" y="445" font-size="8" fill="#1e40af">SignImmE</text>

  <!-- to sl2 -->
  <line x1="540" y1="540" x2="540" y2="565" stroke="#2563eb" stroke-width="1.5"/>
  <line x1="540" y1="565" x2="550" y2="565" stroke="#2563eb" stroke-width="1.5" marker-end="url(#arrow-blue)"/>

  <!-- to shamt SignImmE[10:6] -->
  <line x1="540" y1="540" x2="520" y2="540" stroke="#d97706" stroke-width="2"/>
  <line x1="520" y1="540" x2="520" y2="345" stroke="#d97706" stroke-width="2"/>
  <line x1="520" y1="345" x2="525" y2="345" stroke="#d97706" stroke-width="2" marker-end="url(#arrow-add)"/>

  <!-- Mux to SrcBE -->
  <line x1="580" y1="430" x2="615" y2="430" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="585" y="425" font-size="8" fill="#1e40af">SrcBE</text>

  <!-- sl2 to branch adder -->
  <line x1="585" y1="565" x2="615" y2="565" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>

  <!-- PCPlus4E to branch adder -->
  <line x1="515" y1="630" x2="600" y2="630" stroke="#2563eb" stroke-width="1.5"/>
  <line x1="600" y1="630" x2="600" y2="605" stroke="#2563eb" stroke-width="1.5"/>
  <line x1="600" y1="605" x2="615" y2="605" stroke="#2563eb" stroke-width="1.5" marker-end="url(#arrow-blue)"/>
  <text x="530" y="625" font-size="8" fill="#1e40af">PCPlus4E</text>

  <!-- Branch Adder to EX/MEM PCBranchE -->
  <line x1="645" y1="585" x2="745" y2="585" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="680" y="580" font-size="8" fill="#1e40af">PCBranchE</text>

  <!-- ALUOut to EX/MEM -->
  <line x1="670" y1="395" x2="745" y2="395" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="690" y="390" font-size="8" font-weight="600" fill="#1e40af">ALUOutE</text>

  <!-- Zero to EX/MEM -->
  <line x1="670" y1="430" x2="745" y2="430" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="700" y="425" font-size="8" fill="#1e40af">ZeroE</text>

  <!-- RtE, RdE to RegDst Mux -->
  <line x1="515" y1="475" x2="530" y2="475" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="530" y1="475" x2="530" y2="690" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="530" y1="690" x2="600" y2="690" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="550" y="685" font-size="8" fill="#475569">RtE[4:0]</text>

  <line x1="515" y1="485" x2="525" y2="485" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="525" y1="485" x2="525" y2="710" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="525" y1="710" x2="600" y2="710" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="550" y="718" font-size="8" fill="#475569">RdE[4:0]</text>

  <!-- RegDst Mux to EX/MEM WriteRegE -->
  <line x1="620" y1="700" x2="745" y2="700" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="670" y="695" font-size="8" fill="#475569">WriteRegE[4:0]</text>

  <!-- ==================== STAGE 4: MEMORY (MEM) ==================== -->
  <!-- Branch AND Gate (PCSrcM = BranchM & ZeroM) -->
  <path d="M 830,220 L 850,220 A 15 15 0 0 1 850,250 L 830,250 Z" fill="#ede9fe" stroke="#7c3aed" stroke-width="2" filter="url(#shadow)"/>
  <text x="840" y="238" font-size="10" font-weight="700" fill="#5b21b6" text-anchor="middle">&amp;</text>
  <text x="810" y="228" font-size="8" fill="#7c3aed">BranchM</text>
  <text x="815" y="246" font-size="8" fill="#1e40af">ZeroM</text>

  <!-- Branch AND Gate Inputs -->
  <line x1="775" y1="225" x2="830" y2="225" stroke="#7c3aed" stroke-width="1.5" marker-end="url(#arrow-ctrl)"/>
  <line x1="775" y1="430" x2="795" y2="430" stroke="#2563eb" stroke-width="1.5"/>
  <line x1="795" y1="430" x2="795" y2="245" stroke="#2563eb" stroke-width="1.5"/>
  <line x1="795" y1="245" x2="830" y2="245" stroke="#2563eb" stroke-width="1.5" marker-end="url(#arrow-blue)"/>

  <!-- PCSrcM Route back to IF Mux d1 -->
  <line x1="865" y1="235" x2="880" y2="235" stroke="#7c3aed" stroke-width="2"/>
  <line x1="880" y1="235" x2="880" y2="140" stroke="#7c3aed" stroke-width="2"/>
  <line x1="880" y1="140" x2="70" y2="140" stroke="#7c3aed" stroke-width="2"/>
  <line x1="70" y1="140" x2="70" y2="280" stroke="#7c3aed" stroke-width="2" marker-end="url(#arrow-ctrl)"/>
  <text x="460" y="137" font-size="9" font-weight="700" fill="#7c3aed">PCSrcM</text>

  <!-- PCBranchM feedback to Next-PC Mux d1 -->
  <line x1="775" y1="585" x2="800" y2="585" stroke="#2563eb" stroke-width="2"/>
  <line x1="800" y1="585" x2="800" y2="760" stroke="#2563eb" stroke-width="2"/>
  <line x1="800" y1="760" x2="40" y2="760" stroke="#2563eb" stroke-width="2"/>
  <line x1="40" y1="760" x2="40" y2="350" stroke="#2563eb" stroke-width="2"/>
  <line x1="40" y1="350" x2="50" y2="350" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="400" y="755" font-size="9" font-weight="600" fill="#1e40af">PCBranchM</text>

  <!-- Data Memory (dmem) -->
  <rect x="830" y="350" width="95" height="130" rx="4" fill="#eff6ff" stroke="#2563eb" stroke-width="2" filter="url(#shadow)"/>
  <text x="877" y="380" font-size="12" font-weight="700" fill="#1e40af" text-anchor="middle">Data Memory</text>
  <text x="877" y="396" font-size="9" fill="#64748b" text-anchor="middle">dmem (64w)</text>
  <text x="877" y="410" font-size="8" fill="#16a34a" text-anchor="middle">posedge write / async read</text>

  <text x="836" y="425" font-size="9" fill="#475569">A (addr)</text>
  <text x="836" y="455" font-size="9" fill="#475569">WD (data)</text>
  <text x="877" y="475" font-size="8" fill="#7c3aed" text-anchor="middle">WE (MemWriteM)</text>
  <text x="920" y="425" font-size="9" fill="#1e40af" text-anchor="end">RD</text>

  <!-- dmem inputs -->
  <!-- ALUOutM to dmem Address & MEM/WB -->
  <line x1="775" y1="395" x2="810" y2="395" stroke="#2563eb" stroke-width="2"/>
  <line x1="810" y1="395" x2="810" y2="425" stroke="#2563eb" stroke-width="2"/>
  <line x1="810" y1="425" x2="830" y2="425" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="785" y="390" font-size="8" fill="#1e40af">ALUOutM</text>
  <!-- forward ALUOutM to MEM/WB -->
  <line x1="810" y1="395" x2="975" y2="395" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>

  <!-- WriteDataM to dmem WD -->
  <line x1="775" y1="505" x2="815" y2="505" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="815" y1="505" x2="815" y2="455" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="815" y1="455" x2="830" y2="455" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="780" y="500" font-size="8" fill="#475569">WriteDataM</text>

  <!-- dmem RD to MEM/WB ReadDataM -->
  <line x1="925" y1="425" x2="975" y2="425" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="930" y="420" font-size="8" fill="#1e40af">ReadDataM</text>

  <!-- WriteRegM to MEM/WB -->
  <line x1="775" y1="700" x2="975" y2="700" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="860" y="695" font-size="8" fill="#475569">WriteRegM[4:0]</text>

  <!-- ==================== STAGE 5: WRITEBACK (WB) ==================== -->
  <!-- Result Mux (MemtoRegW) -->
  <polygon points="1050,380 1070,395 1070,445 1050,460" fill="#ffffff" stroke="#2563eb" stroke-width="2" filter="url(#shadow)"/>
  <text x="1057" y="405" font-size="8" fill="#475569">0</text>
  <text x="1057" y="435" font-size="8" fill="#475569">1</text>
  <text x="1060" y="375" font-size="8" fill="#7c3aed">MemtoRegW</text>

  <!-- MEM/WB Outputs -->
  <!-- ALUOutW to Mux d0 -->
  <line x1="1005" y1="395" x2="1050" y2="395" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="1010" y="390" font-size="8" fill="#1e40af">ALUOutW</text>

  <!-- ReadDataW to Mux d1 -->
  <line x1="1005" y1="425" x2="1050" y2="425" stroke="#2563eb" stroke-width="2" marker-end="url(#arrow-blue)"/>
  <text x="1010" y="435" font-size="8" fill="#1e40af">ReadDataW</text>

  <!-- ResultW from Mux back to Regfile WD3 -->
  <line x1="1070" y1="420" x2="1100" y2="420" stroke="#2563eb" stroke-width="2.5"/>
  <line x1="1100" y1="420" x2="1100" y2="780" stroke="#2563eb" stroke-width="2.5"/>
  <line x1="1100" y1="780" x2="310" y2="780" stroke="#2563eb" stroke-width="2.5"/>
  <line x1="310" y1="780" x2="310" y2="450" stroke="#2563eb" stroke-width="2.5"/>
  <line x1="310" y1="450" x2="330" y2="450" stroke="#2563eb" stroke-width="2.5" marker-end="url(#arrow-blue)"/>
  <text x="700" y="775" font-size="10" font-weight="700" fill="#1e40af">ResultW [31:0] (Writeback Bus)</text>

  <!-- WriteRegW back to Regfile A3 -->
  <line x1="1005" y1="700" x2="1080" y2="700" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="1080" y1="700" x2="1080" y2="770" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="1080" y1="770" x2="320" y2="770" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="320" y1="770" x2="320" y2="425" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="320" y1="425" x2="330" y2="425" stroke="#1e293b" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="820" y="765" font-size="8" fill="#475569">WriteRegW [4:0]</text>

  <!-- RegWriteW back to Regfile WE3 -->
  <line x1="1005" y1="180" x2="1120" y2="180" stroke="#7c3aed" stroke-width="1.5"/>
  <line x1="1120" y1="180" x2="1120" y2="795" stroke="#7c3aed" stroke-width="1.5"/>
  <line x1="1120" y1="795" x2="375" y2="795" stroke="#7c3aed" stroke-width="1.5"/>
  <line x1="375" y1="795" x2="375" y2="465" stroke="#7c3aed" stroke-width="1.5" marker-end="url(#arrow-ctrl)"/>
  <text x="750" y="792" font-size="9" font-weight="600" fill="#7c3aed">RegWriteW</text>
</svg>
"""

with open(r'C:\Users\monae\OneDrive\Desktop\MIPS-architecture-main\MIPS-architecture-main\report\architecture_diagram.svg', 'w', encoding='utf-8') as f:
    f.write(svg_content)

print("SVG generated successfully!")
