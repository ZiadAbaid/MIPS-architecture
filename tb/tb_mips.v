`timescale 1ns/1ps
`default_nettype none

// tb_mips: Top-level self-checking testbench for the 5-stage pipelined MIPS32 processor.
// Supports: default (program1), -d PROG2 (program2), -d PROG_HAZARDS (hazards), -d PROG_CONV (conv).
// Prints final registers/memory, cycle/stall/flush/CPI counters, and PASS/FAIL.
module tb_mips;
    localparam DIR = "C:/Users/monae/OneDrive/Desktop/MIPS-architecture-main/MIPS-architecture-main/programs/";

`ifdef PROG_CONV
    parameter        PROG      = "conv";
    localparam       DMEM_PATH = {DIR, "conv_data.hex"};
    localparam [31:0] END_PC   = 32'd84;   // 21 instructions (0x00..0x50)
`elsif PROG_HAZARDS
    parameter        PROG      = "hazards";
    localparam       DMEM_PATH = "";
    localparam [31:0] END_PC   = 32'd160;  // 40 instructions (0x00..0x9C)
`elsif PROG2
    parameter        PROG      = "program2";
    localparam       DMEM_PATH = "";
    localparam [31:0] END_PC   = 32'd132;  // 33 instructions (0x00..0x80)
`else
    parameter        PROG      = "program1";
    localparam       DMEM_PATH = "";
    localparam [31:0] END_PC   = 32'd48;   // 12 instructions (0x00..0x2C)
`endif

    reg clk   = 1'b0;
    reg reset = 1'b1;
    integer errors = 0;

    // Performance & hazard counters
    integer cycles        = 0;
    integer instr_count   = 0;
    integer stall_bubbles = 0;
    integer flush_bubbles = 0;
    reg valid_d = 1'b0;
    reg valid_e = 1'b0;
    reg valid_m = 1'b0;
    reg valid_w = 1'b0;
    reg done_counting = 1'b0;

    // Scalar probe wires so Vivado VCD logs data memory words cleanly
    wire [31:0] dbg_mem1 = dut.dmem.RAM[1];
    wire [31:0] dbg_mem2 = dut.dmem.RAM[2];
    wire [31:0] dbg_mem3 = dut.dmem.RAM[3];
    wire [31:0] dbg_y0   = dut.dmem.RAM[16];
    wire [31:0] dbg_y1   = dut.dmem.RAM[17];
    wire [31:0] dbg_y2   = dut.dmem.RAM[18];
    wire [31:0] dbg_y3   = dut.dmem.RAM[19];
    wire [31:0] dbg_y4   = dut.dmem.RAM[20];

    mips #(
        .IMEM_FILE({DIR, PROG, ".hex"}),
        .DMEM_FILE(DMEM_PATH)
    ) dut (
        .clk(clk),
        .reset(reset)
    );

    always #5 clk = ~clk;

    always @(posedge clk) begin
        if (reset == 1'b1) begin
            cycles        <= 0;
            instr_count   <= 0;
            stall_bubbles <= 0;
            flush_bubbles <= 0;
            valid_d       <= 1'b0;
            valid_e       <= 1'b0;
            valid_m       <= 1'b0;
            valid_w       <= 1'b0;
            done_counting <= 1'b0;
        end else if (!done_counting) begin
            if ((dut.dp.PCF >= END_PC) && !valid_d && !valid_e && !valid_m && !valid_w) begin
                done_counting <= 1'b1;
            end else begin
                cycles <= cycles + 1;

                if (valid_w)
                    instr_count <= instr_count + 1;

                if (dut.dp.StallD)
                    stall_bubbles <= stall_bubbles + 1;
                else if (dut.dp.FlushD)
                    flush_bubbles <= flush_bubbles + 1;

                valid_w <= valid_m;
                valid_m <= valid_e;
                valid_e <= dut.dp.FlushE ? 1'b0 : valid_d;

                if (!dut.dp.StallD) begin
                    if (dut.dp.FlushD)
                        valid_d <= 1'b0;
                    else
                        valid_d <= (dut.dp.PCF < END_PC);
                end
            end
        end
    end

    task check_reg;
        input [4:0]  reg_num;
        input [31:0] expected;
        begin
            if (dut.dp.rf.rf[reg_num] !== expected) begin
                $display("FAIL reg[%0d]: got %0d (0x%08h), expected %0d (0x%08h)",
                         reg_num, $signed(dut.dp.rf.rf[reg_num]), dut.dp.rf.rf[reg_num],
                         $signed(expected), expected);
                errors = errors + 1;
            end
        end
    endtask

    task check_dmem;
        input [5:0]  word_idx;
        input [31:0] expected;
        begin
            if (dut.dmem.RAM[word_idx] !== expected) begin
                $display("FAIL dmem[%0d] (byte %0d): got %0d (0x%08h), expected %0d (0x%08h)",
                         word_idx, word_idx * 4, $signed(dut.dmem.RAM[word_idx]), dut.dmem.RAM[word_idx],
                         $signed(expected), expected);
                errors = errors + 1;
            end
        end
    endtask

    task check_int;
        input integer got;
        input integer expected;
        input [191:0] label;
        begin
            if (got !== expected) begin
                $display("FAIL %s: got %0d, expected %0d", label, got, expected);
                errors = errors + 1;
            end
        end
    endtask

    initial begin
        repeat (2) @(posedge clk);
        #1;
        reset = 1'b0;

        wait (done_counting == 1'b1 || cycles >= 300);
        #1;

        if (!done_counting) begin
            $display("FAIL %s: timed out waiting for pipeline drain at cycle %0d", PROG, cycles);
            errors = errors + 1;
        end

        $display("=== Final Register Values (%s) ===", PROG);
        $display("$v0 (r2)  = %0d (0x%08h)", $signed(dut.dp.rf.rf[2]),  dut.dp.rf.rf[2]);
        $display("$v1 (r3)  = %0d (0x%08h)", $signed(dut.dp.rf.rf[3]),  dut.dp.rf.rf[3]);
        $display("$a0 (r4)  = %0d (0x%08h)", $signed(dut.dp.rf.rf[4]),  dut.dp.rf.rf[4]);
        $display("$a1 (r5)  = %0d (0x%08h)", $signed(dut.dp.rf.rf[5]),  dut.dp.rf.rf[5]);
        $display("$a2 (r6)  = %0d (0x%08h)", $signed(dut.dp.rf.rf[6]),  dut.dp.rf.rf[6]);
        $display("$a3 (r7)  = %0d (0x%08h)", $signed(dut.dp.rf.rf[7]),  dut.dp.rf.rf[7]);
        $display("$t0 (r8)  = %0d (0x%08h)", $signed(dut.dp.rf.rf[8]),  dut.dp.rf.rf[8]);
        $display("$t1 (r9)  = %0d (0x%08h)", $signed(dut.dp.rf.rf[9]),  dut.dp.rf.rf[9]);
        $display("$t2 (r10) = %0d (0x%08h)", $signed(dut.dp.rf.rf[10]), dut.dp.rf.rf[10]);
        $display("$t3 (r11) = %0d (0x%08h)", $signed(dut.dp.rf.rf[11]), dut.dp.rf.rf[11]);
        $display("$t4 (r12) = %0d (0x%08h)", $signed(dut.dp.rf.rf[12]), dut.dp.rf.rf[12]);
        $display("$t5 (r13) = %0d (0x%08h)", $signed(dut.dp.rf.rf[13]), dut.dp.rf.rf[13]);
        $display("$t6 (r14) = %0d (0x%08h)", $signed(dut.dp.rf.rf[14]), dut.dp.rf.rf[14]);
        $display("$t7 (r15) = %0d (0x%08h)", $signed(dut.dp.rf.rf[15]), dut.dp.rf.rf[15]);
        $display("$s0 (r16) = %0d (0x%08h)", $signed(dut.dp.rf.rf[16]), dut.dp.rf.rf[16]);
        $display("$s1 (r17) = %0d (0x%08h)", $signed(dut.dp.rf.rf[17]), dut.dp.rf.rf[17]);
        $display("$s2 (r18) = %0d (0x%08h)", $signed(dut.dp.rf.rf[18]), dut.dp.rf.rf[18]);
        $display("$s3 (r19) = %0d (0x%08h)", $signed(dut.dp.rf.rf[19]), dut.dp.rf.rf[19]);
        $display("$s4 (r20) = %0d (0x%08h)", $signed(dut.dp.rf.rf[20]), dut.dp.rf.rf[20]);
        $display("$s5 (r21) = %0d (0x%08h)", $signed(dut.dp.rf.rf[21]), dut.dp.rf.rf[21]);
        $display("$s6 (r22) = %0d (0x%08h)", $signed(dut.dp.rf.rf[22]), dut.dp.rf.rf[22]);
        $display("$s7 (r23) = %0d (0x%08h)", $signed(dut.dp.rf.rf[23]), dut.dp.rf.rf[23]);
        $display("$t8 (r24) = %0d (0x%08h)", $signed(dut.dp.rf.rf[24]), dut.dp.rf.rf[24]);
        $display("$t9 (r25) = %0d (0x%08h)", $signed(dut.dp.rf.rf[25]), dut.dp.rf.rf[25]);
        $display("MAC ACC   = %0d (0x%08h)", $signed(dut.dp.mac.ACC), dut.dp.mac.ACC);

        $display("=== Performance Counters (%s) ===", PROG);
        $display("Executed Instructions = %0d", instr_count);
        $display("Total Clock Cycles    = %0d", cycles);
        $display("Stall Bubbles         = %0d", stall_bubbles);
        $display("Flush Bubbles         = %0d", flush_bubbles);
        if (instr_count > 0)
            $display("CPI                   = %0.4f", (cycles * 1.0) / instr_count);

        if (PROG == "dbg1_addi") begin
            check_reg(5'd8, 32'd5);
        end else if (PROG == "program1") begin
            check_reg(5'd8,  32'd5);   // $t0 = 5
            check_reg(5'd9,  32'd10);  // $t1 = 10
            check_reg(5'd10, 32'd15);  // $t2 = 15
            check_reg(5'd11, 32'd5);   // $t3 = 5
            check_reg(5'd12, 32'd0);   // $t4 = 0
            check_reg(5'd13, 32'd15);  // $t5 = 15
            check_reg(5'd14, 32'd15);  // $t6 = 15
            check_reg(5'd15, 32'd40);  // $t7 = 40
            check_reg(5'd16, 32'd5);   // $s0 = 5
            check_reg(5'd17, 32'd5);   // $s1 = 5
        end else if (PROG == "program2") begin
            $display("=== Final Data Memory Values (%s) ===", PROG);
            $display("Mem[16] (word 4) = 0x%08h", dut.dmem.RAM[4]);
            $display("Mem[20] (word 5) = 0x%08h", dut.dmem.RAM[5]);
            $display("Mem[24] (word 6) = 0x%08h", dut.dmem.RAM[6]);

            check_reg(5'd8,  32'hFFFF_FFF4); // $t0 = -12
            check_reg(5'd9,  32'h0000_00FF); // $t1 = 255
            check_reg(5'd10, 32'h0000_F0F0); // $t2 = 0x0000F0F0
            check_reg(5'd11, 32'h0000_8004); // $t3 = 0x00008004
            check_reg(5'd12, 32'h0000_0FFF); // $t4 = 0x00000FFF
            check_reg(5'd13, 32'h0000_0F0F); // $t5 = 0x00000F0F
            check_reg(5'd14, 32'hFFFF_7000); // $t6 = 0xFFFF7000
            check_reg(5'd15, 32'hFFFF_FFFD); // $t7 = -3
            check_reg(5'd16, 32'hFFFF_7000); // $s0 = 0xFFFF7000
            check_reg(5'd17, 32'h0000_0F0F); // $s1 = 0x00000F0F
            check_reg(5'd18, 32'h0000_0001); // $s2 = 1
            check_reg(5'd19, 32'h0000_0007); // $s3 = 7

            check_dmem(6'd4, 32'hFFFF_7000); // Mem[16]
            check_dmem(6'd5, 32'h0000_0F0F); // Mem[20]
            check_dmem(6'd6, 32'h0000_0007); // Mem[24]
        end else if (PROG == "hazards") begin
            $display("=== Final Data Memory Values (%s) ===", PROG);
            $display("Mem[4]  (word 1) = %0d (0x%08h)", $signed(dut.dmem.RAM[1]), dut.dmem.RAM[1]);
            $display("Mem[8]  (word 2) = %0d (0x%08h)", $signed(dut.dmem.RAM[2]), dut.dmem.RAM[2]);
            $display("Mem[12] (word 3) = %0d (0x%08h)", $signed(dut.dmem.RAM[3]), dut.dmem.RAM[3]);

            check_reg(5'd8,  32'd10); // $t0
            check_reg(5'd9,  32'd3);  // $t1
            check_reg(5'd10, 32'd13); // $t2
            check_reg(5'd11, 32'd10); // $t3
            check_reg(5'd12, 32'd5);  // $t4
            check_reg(5'd13, 32'd15); // $t5
            check_reg(5'd14, 32'd7);  // $t6
            check_reg(5'd15, 32'd2);  // $t7
            check_reg(5'd16, 32'd17); // $s0
            check_reg(5'd17, 32'd17); // $s1
            check_reg(5'd18, 32'd20); // $s2
            check_reg(5'd19, 32'd9);  // $s3
            check_reg(5'd20, 32'd6);  // $s4
            check_reg(5'd21, 32'd10); // $s5
            check_reg(5'd22, 32'd4);  // $s6
            check_reg(5'd23, 32'd6);  // $s7
            check_reg(5'd24, 32'd5);  // $t8
            check_reg(5'd25, 32'd17); // $t9
            check_reg(5'd4,  32'd15); // $a0
            check_reg(5'd5,  32'd27); // $a1
            check_reg(5'd6,  32'd5);  // $a2
            check_reg(5'd7,  32'd42); // $a3
            check_reg(5'd2,  32'd52); // $v0
            check_reg(5'd3,  32'd52); // $v1
            check_reg(5'd0,  32'd0);  // $zero invariant

            check_dmem(6'd1, 32'd17); // Mem[4]
            check_dmem(6'd2, 32'd5);  // Mem[8]
            check_dmem(6'd3, 32'd52); // Mem[12]

            if (dut.dp.mac.ACC !== 32'd52) begin
                $display("FAIL MAC ACC: got %0d, expected 52", $signed(dut.dp.mac.ACC));
                errors = errors + 1;
            end

            check_int(instr_count,   38, "hazards instr_count");
            check_int(stall_bubbles, 6,  "hazards stall_bubbles");
            check_int(flush_bubbles, 2,  "hazards flush_bubbles");
            check_int(cycles,        50, "hazards cycles");
        end else if (PROG == "conv") begin
            $display("=== Final Data Memory Values (%s) ===", PROG);
            $display("Mem[64] (word 16, y[0]) = %0d (0x%08h)", $signed(dut.dmem.RAM[16]), dut.dmem.RAM[16]);
            $display("Mem[68] (word 17, y[1]) = %0d (0x%08h)", $signed(dut.dmem.RAM[17]), dut.dmem.RAM[17]);
            $display("Mem[72] (word 18, y[2]) = %0d (0x%08h)", $signed(dut.dmem.RAM[18]), dut.dmem.RAM[18]);
            $display("Mem[76] (word 19, y[3]) = %0d (0x%08h)", $signed(dut.dmem.RAM[19]), dut.dmem.RAM[19]);
            $display("Mem[80] (word 20, y[4]) = %0d (0x%08h)", $signed(dut.dmem.RAM[20]), dut.dmem.RAM[20]);

            check_dmem(6'd16, 32'd9);  // y[0]
            check_dmem(6'd17, 32'd14); // y[1]
            check_dmem(6'd18, 32'd19); // y[2]
            check_dmem(6'd19, 32'd24); // y[3]
            check_dmem(6'd20, 32'd29); // y[4]

            check_reg(5'd19, 32'd29);  // $s3
            check_reg(5'd20, 32'd29);  // $s4
            check_reg(5'd0,  32'd0);   // $zero invariant

            if (dut.dp.mac.ACC !== 32'd29) begin
                $display("FAIL MAC ACC: got %0d, expected 29", $signed(dut.dp.mac.ACC));
                errors = errors + 1;
            end

            check_int(instr_count,   72,  "conv instr_count");
            check_int(stall_bubbles, 25,  "conv stall_bubbles");
            check_int(flush_bubbles, 5,   "conv flush_bubbles");
            check_int(cycles,        106, "conv cycles");
        end

        if (errors == 0)
            $display("PASS tb_mips %s", PROG);
        else
            $display("FAIL tb_mips %s: %0d errors", PROG, errors);

        $finish;
    end
endmodule
`default_nettype wire
