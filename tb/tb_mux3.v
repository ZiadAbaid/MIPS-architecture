// tb_mux3: Self-checking testbench for parameterized 3-to-1 multiplexer (32-bit and 5-bit).
`timescale 1ns/1ps
`default_nettype none

module tb_mux3;
    reg  [31:0] d0_32 = 32'd0;
    reg  [31:0] d1_32 = 32'd0;
    reg  [31:0] d2_32 = 32'd0;
    reg  [1:0]  s_32  = 2'b00;
    wire [31:0] y_32;

    reg  [4:0]  d0_5  = 5'd0;
    reg  [4:0]  d1_5  = 5'd0;
    reg  [4:0]  d2_5  = 5'd0;
    reg  [1:0]  s_5   = 2'b00;
    wire [4:0]  y_5;

    integer errors = 0;

    mux3 #(.WIDTH(32)) dut32 (
        .d0(d0_32),
        .d1(d1_32),
        .d2(d2_32),
        .s(s_32),
        .y(y_32)
    );

    mux3 #(.WIDTH(5)) dut5 (
        .d0(d0_5),
        .d1(d1_5),
        .d2(d2_5),
        .s(s_5),
        .y(y_5)
    );

    task check32;
        input [1:0]  sel;
        input [31:0] exp_y;
        begin
            s_32 = sel;
            #1;
            if (y_32 !== exp_y) begin
                $display("FAIL mux3(32) s=%b: got 0x%08h, expected 0x%08h", sel, y_32, exp_y);
                errors = errors + 1;
            end
        end
    endtask

    task check5;
        input [1:0] sel;
        input [4:0] exp_y;
        begin
            s_5 = sel;
            #1;
            if (y_5 !== exp_y) begin
                $display("FAIL mux3(5) s=%b: got 0x%02h, expected 0x%02h", sel, y_5, exp_y);
                errors = errors + 1;
            end
        end
    endtask

    initial begin
        d0_32 = 32'hAAAA_0000;
        d1_32 = 32'hBBBB_1111;
        d2_32 = 32'hCCCC_2222;
        check32(2'b00, 32'hAAAA_0000);
        check32(2'b01, 32'hBBBB_1111);
        check32(2'b10, 32'hCCCC_2222);
        check32(2'b11, 32'hCCCC_2222);

        d0_32 = 32'h1234_5678;
        d1_32 = 32'h9ABC_DEF0;
        d2_32 = 32'h0F0F_F0F0;
        check32(2'b00, 32'h1234_5678);
        check32(2'b01, 32'h9ABC_DEF0);
        check32(2'b10, 32'h0F0F_F0F0);
        check32(2'b11, 32'h0F0F_F0F0);

        d0_5 = 5'd3;
        d1_5 = 5'd12;
        d2_5 = 5'd27;
        check5(2'b00, 5'd3);
        check5(2'b01, 5'd12);
        check5(2'b10, 5'd27);
        check5(2'b11, 5'd27);

        if (errors == 0)
            $display("PASS tb_mux3");
        else
            $display("FAIL tb_mux3: %0d errors", errors);

        $finish;
    end
endmodule
`default_nettype wire
