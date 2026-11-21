`timescale 1ns/1ps
`default_nettype none

// tb_mips: Top-level testbench for the 5-stage pipelined MIPS32 processor.
// Runs the selected program from programs/<PROG>.hex, prints $t0-$s1, and checks PASS/FAIL.
module tb_mips;
    localparam DIR  = "C:/MATERIAL/semester 7/Microcomputer applications/mips_m1/programs/";
    parameter  PROG = "program1";

    reg clk   = 1'b0;
    reg reset = 1'b1;
    integer errors = 0;

    mips #(.IMEM_FILE({DIR, PROG, ".hex"})) dut (
        .clk(clk),
        .reset(reset)
    );

    always #5 clk = ~clk;

    task check_reg;
        input [4:0]  reg_num;
        input [31:0] expected;
        begin
            if (dut.dp.rf.rf[reg_num] !== expected) begin
                $display("FAIL reg[%0d]: got %0d (0x%08h), expected %0d (0x%08h)",
                         reg_num, dut.dp.rf.rf[reg_num], dut.dp.rf.rf[reg_num], expected, expected);
                errors = errors + 1;
            end
        end
    endtask

    initial begin
        repeat (2) @(posedge clk);
        #1;
        reset = 1'b0;

        repeat (200) @(posedge clk);
        #1;

        $display("=== Final Register Values (%s) ===", PROG);
        $display("$t0 (r8)  = %0d (0x%08h)", dut.dp.rf.rf[8],  dut.dp.rf.rf[8]);
        $display("$t1 (r9)  = %0d (0x%08h)", dut.dp.rf.rf[9],  dut.dp.rf.rf[9]);
        $display("$t2 (r10) = %0d (0x%08h)", dut.dp.rf.rf[10], dut.dp.rf.rf[10]);
        $display("$t3 (r11) = %0d (0x%08h)", dut.dp.rf.rf[11], dut.dp.rf.rf[11]);
        $display("$t4 (r12) = %0d (0x%08h)", dut.dp.rf.rf[12], dut.dp.rf.rf[12]);
        $display("$t5 (r13) = %0d (0x%08h)", dut.dp.rf.rf[13], dut.dp.rf.rf[13]);
        $display("$t6 (r14) = %0d (0x%08h)", dut.dp.rf.rf[14], dut.dp.rf.rf[14]);
        $display("$t7 (r15) = %0d (0x%08h)", dut.dp.rf.rf[15], dut.dp.rf.rf[15]);
        $display("$s0 (r16) = %0d (0x%08h)", dut.dp.rf.rf[16], dut.dp.rf.rf[16]);
        $display("$s1 (r17) = %0d (0x%08h)", dut.dp.rf.rf[17], dut.dp.rf.rf[17]);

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
        end

        if (errors == 0)
            $display("PASS tb_mips %s", PROG);
        else
            $display("FAIL tb_mips %s: %0d errors", PROG, errors);

        $finish;
    end
endmodule
`default_nettype wire
