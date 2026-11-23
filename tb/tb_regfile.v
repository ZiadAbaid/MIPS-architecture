// tb_regfile: Self-checking testbench for 32x32 register file.
`timescale 1ns/1ps
`default_nettype none 

module tb_regfile; 
    reg clk = 1'b0; 
    reg WE3 = 1'b0; 
    reg [4:0]  A1 = 5'd0;
    reg [4:0]  A2 = 5'd0;
    reg [4:0]  A3 = 5'd0;
    reg [31:0] WD3 = 32'd0;
    wire [31:0] RD1;
    wire [31:0] RD2;
    integer errors = 0;
    reg sim_done = 1'b0;

    regfile dut (
        .clk(clk),
        .A1(A1),
        .A2(A2),
        .A3(A3),
        .WD3(WD3),
        .WE3(WE3),
        .RD1(RD1),
        .RD2(RD2)
    ); 

    always begin
        if (sim_done)
            wait (!sim_done);
        else
            #5 clk = ~clk;
    end

    initial begin
        // 1. Initial state: check reading zero register
        A1 = 5'd0;
        A2 = 5'd0;
        #1;
        if (RD1 !== 32'd0 || RD2 !== 32'd0) begin
            $display("FAIL: Initial $zero read not zero (RD1=0x%08h, RD2=0x%08h)", RD1, RD2);
            errors = errors + 1;
        end

        // 2. Write $t0 (reg 8) and $t1 (reg 9), synced to @(negedge clk); #1;
        @(posedge clk); #1;
        WE3 = 1'b1; A3 = 5'd8; WD3 = 32'h00000055;
        @(negedge clk); #1;

        @(posedge clk); #1;
        WE3 = 1'b1; A3 = 5'd9; WD3 = 32'h000000AA;
        @(negedge clk); #1;
        WE3 = 1'b0;

        // Dual-reading on RD1/RD2
        A1 = 5'd8; A2 = 5'd9;
        #1;
        if (RD1 !== 32'h00000055) begin
            $display("FAIL: Dual-read RD1 ($t0) got 0x%08h, expected 0x00000055", RD1);
            errors = errors + 1;
        end
        if (RD2 !== 32'h000000AA) begin
            $display("FAIL: Dual-read RD2 ($t1) got 0x%08h, expected 0x000000AA", RD2);
            errors = errors + 1;
        end

        // 3. Write-then-read in one cycle (A1 == A3)
        @(posedge clk); #1;
        A1 = 5'd10; A3 = 5'd10; WD3 = 32'h12345678; WE3 = 1'b1;
        #1;
        if (RD1 === 32'h12345678) begin
            $display("FAIL: RD1 updated before negedge write");
            errors = errors + 1;
        end
        @(negedge clk); #1;
        if (RD1 !== 32'h12345678) begin
            $display("FAIL: Write-then-read same cycle failed (RD1=0x%08h)", RD1);
            errors = errors + 1;
        end

        // 4. Writing to $zero (WE3=1, A3=0) keeps it 0
        @(posedge clk); #1;
        A3 = 5'd0; WD3 = 32'hFFFFFFFF; WE3 = 1'b1;
        @(negedge clk); #1;
        WE3 = 1'b0;
        A1 = 5'd0;
        #1;
        if (RD1 !== 32'd0) begin
            $display("FAIL: Writing to $zero altered register 0 (RD1=0x%08h)", RD1);
            errors = errors + 1;
        end

        // 5. WE3=0 does not overwrite
        @(posedge clk); #1;
        A3 = 5'd8; WD3 = 32'hDEADBEEF; WE3 = 1'b0;
        @(negedge clk); #1;
        A1 = 5'd8;
        #1;
        if (RD1 !== 32'h00000055) begin
            $display("FAIL: Overwritten with WE3=0 (RD1=0x%08h, expected 0x00000055)", RD1);
            errors = errors + 1;
        end

        if (errors == 0)
            $display("PASS tb_regfile");
        else
            $display("FAIL tb_regfile: %0d errors", errors);

        #10;
        sim_done = 1'b1;
        $finish;
    end
endmodule
`default_nettype wire
