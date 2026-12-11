// tb_mac_unit: Self-checking testbench for EX-stage MAC unit.
`timescale 1ns/1ps
`default_nettype none

module tb_mac_unit;
    reg         clk   = 1'b0;
    reg         reset = 1'b1;
    reg         MACE  = 1'b0;
    reg         AccE  = 1'b0;
    reg  [31:0] SrcAE = 32'd0;
    reg  [31:0] SrcBE = 32'd0;
    wire [31:0] MACResult;
    integer     errors = 0;

    mac_unit dut (
        .clk(clk),
        .reset(reset),
        .MACE(MACE),
        .AccE(AccE),
        .SrcAE(SrcAE),
        .SrcBE(SrcBE),
        .MACResult(MACResult)
    );

    always #5 clk = ~clk;

    task step_mac;
        input        mac_en;
        input        acc_en;
        input [31:0] a_in;
        input [31:0] b_in;
        input [31:0] exp_res;
        input [31:0] exp_acc;
        input [127:0] name;
        begin
            MACE  = mac_en;
            AccE  = acc_en;
            SrcAE = a_in;
            SrcBE = b_in;
            #1;
            if (MACResult !== exp_res) begin
                $display("FAIL %s (comb): MACResult=0x%08h (%0d), exp 0x%08h (%0d)",
                         name, MACResult, $signed(MACResult), exp_res, $signed(exp_res));
                errors = errors + 1;
            end
            @(posedge clk);
            #1;
            if (dut.ACC !== exp_acc) begin
                $display("FAIL %s (ACC): ACC=0x%08h (%0d), exp 0x%08h (%0d)",
                         name, dut.ACC, $signed(dut.ACC), exp_acc, $signed(exp_acc));
                errors = errors + 1;
            end
            @(negedge clk);
        end
    endtask

    initial begin
        // 1. Initial async reset clears ACC
        #1;
        if (dut.ACC !== 32'd0) begin
            $display("FAIL init reset: ACC=0x%08h, exp 0x00000000", dut.ACC);
            errors = errors + 1;
        end
        @(negedge clk);
        reset = 1'b0;

        // 2. First tap (acc = 0): 1 * 2 = 2
        step_mac(1'b1, 1'b0, 32'd1, 32'd2, 32'd2, 32'd2, "tap0_acc0");

        // 3. Accumulate tap 2 (acc = 1): 2 + 2 * 1 = 4
        step_mac(1'b1, 1'b1, 32'd2, 32'd1, 32'd4, 32'd4, "tap1_acc1");

        // 4. Accumulate tap 3 (acc = 1): 4 + 3 * 3 = 13
        step_mac(1'b1, 1'b1, 32'd3, 32'd3, 32'd13, 32'd13, "tap2_acc1");

        // 5. Negative operand tap 4 (acc = 1): 13 + 4 * (-1) = 9
        step_mac(1'b1, 1'b1, 32'd4, 32'hFFFF_FFFF, 32'd9, 32'd9, "tap3_neg_op");

        // 6. Hold with MACE = 0, AccE = 1: MACResult = 9 + 10*20 = 209, ACC stays 9
        step_mac(1'b0, 1'b1, 32'd10, 32'd20, 32'd209, 32'd9, "hold_mace0_acc1");

        // 7. Hold with MACE = 0, AccE = 0: MACResult = 7*8 = 56, ACC stays 9
        step_mac(1'b0, 1'b0, 32'd7, 32'd8, 32'd56, 32'd9, "hold_mace0_acc0");

        // 8. Zero operand accumulate: 9 + 0 * 99 = 9
        step_mac(1'b1, 1'b1, 32'd0, 32'd99, 32'd9, 32'd9, "zero_op_acc1");

        // 9. Restart after accumulated sum (acc = 0): 5 * 6 = 30
        step_mac(1'b1, 1'b0, 32'd5, 32'd6, 32'd30, 32'd30, "restart_acc0");

        // 10. Negative x negative accumulate: 30 + (-3) * (-4) = 42
        step_mac(1'b1, 1'b1, -32'sd3, -32'sd4, 32'd42, 32'd42, "neg_x_neg");

        // 11. Signed 32-bit wrap-around: 0x7FFF_FFFF * 2 = 0xFFFF_FFFE
        step_mac(1'b1, 1'b0, 32'h7FFF_FFFF, 32'd2, 32'hFFFF_FFFE, 32'hFFFF_FFFE, "wrap_32bit");

        // 12. Mid-run async reset, then accumulate with acc = 1: 0 + 3 * 4 = 12
        reset = 1'b1;
        #1;
        if (dut.ACC !== 32'd0) begin
            $display("FAIL mid async reset: ACC=0x%08h, exp 0x00000000", dut.ACC);
            errors = errors + 1;
        end
        @(negedge clk);
        reset = 1'b0;
        step_mac(1'b1, 1'b1, 32'd3, 32'd4, 32'd12, 32'd12, "post_reset_acc1");

        if (errors == 0)
            $display("PASS tb_mac_unit");
        else
            $display("FAIL tb_mac_unit: %0d errors", errors);

        $finish;
    end
endmodule
`default_nettype wire
