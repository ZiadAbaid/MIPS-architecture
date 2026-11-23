// tb_dmem: Self-checking testbench for 64-word data memory.
`timescale 1ns/1ps
`default_nettype none 

module tb_dmem;
    reg clk = 1'b0; 
    reg WE = 1'b0; 
    reg [31:0] WD = 32'd0; 
    reg [31:0] A = 32'd0;
    wire [31:0] RD;
    integer errors = 0;
    reg sim_done = 1'b0;

    dmem dut (
        .clk(clk),
        .WE(WE),
        .WD(WD),
        .A(A),
        .RD(RD)
    );

    always begin
        if (sim_done)
            wait (!sim_done);
        else
            #5 clk = ~clk;
    end

    initial begin 
        // 1. Test initial 0 at address 0
        A = 32'd0;
        WE = 1'b0;
        #1;
        if (RD !== 32'd0) begin
            $display("FAIL: Initial memory at A=0 is not 0 (got 0x%08h)", RD);
            errors = errors + 1;
        end

        // 2. Write at A=8
        WE = 1'b1;
        WD = 32'hDEADBEEF;
        A  = 32'd8;
        @(posedge clk); #1;
        if (RD !== 32'hDEADBEEF) begin
            $display("FAIL: Write at A=8 failed (got 0x%08h, expected 0xDEADBEEF)", RD);
            errors = errors + 1;
        end

        // 3. WE=0 no-overwrite at A=8
        WE = 1'b0;
        WD = 32'h12345678;
        A  = 32'd8;
        @(posedge clk); #1;
        if (RD !== 32'hDEADBEEF) begin
            $display("FAIL: WE=0 no-overwrite failed (got 0x%08h, expected 0xDEADBEEF)", RD);
            errors = errors + 1;
        end

        // 4. A=4 still 0
        WE = 1'b0;
        A  = 32'd4;
        #1;
        if (RD !== 32'd0) begin
            $display("FAIL: A=4 is not 0 (got 0x%08h)", RD);
            errors = errors + 1;
        end

        // 5. Last word at A=252 (word index 63)
        WE = 1'b1;
        WD = 32'hCAFE0001;
        A  = 32'd252;
        @(posedge clk); #1;
        if (RD !== 32'hCAFE0001) begin
            $display("FAIL: Write to last word A=252 failed (got 0x%08h, expected 0xCAFE0001)", RD);
            errors = errors + 1;
        end

        // Read back with WE=0
        WE = 1'b0;
        A  = 32'd252;
        #1;
        if (RD !== 32'hCAFE0001) begin
            $display("FAIL: Read back last word A=252 failed (got 0x%08h)", RD);
            errors = errors + 1;
        end

        if (errors == 0)
            $display("PASS tb_dmem");
        else
            $display("FAIL tb_dmem: %0d errors", errors);

        #10;
        sim_done = 1'b1;
        $finish;
    end
endmodule
`default_nettype wire
