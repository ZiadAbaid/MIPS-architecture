// tb_dmem: Self-checking testbench for 64-word data memory.
`timescale 1ns/1ps
`default_nettype none 

module tb_dmem;
    localparam DIR = "C:/Users/monae/OneDrive/Desktop/MIPS-architecture-main/MIPS-architecture-main/programs/";

    reg clk = 1'b0; 
    reg WE = 1'b0; 
    reg [31:0] WD = 32'd0; 
    reg [31:0] A = 32'd0;
    wire [31:0] RD;

    reg WE_init = 1'b0;
    reg [31:0] WD_init = 32'd0;
    reg [31:0] A_init = 32'd0;
    wire [31:0] RD_init;

    integer errors = 0;
    integer idx;
    reg sim_done = 1'b0;

    dmem dut (
        .clk(clk),
        .WE(WE),
        .WD(WD),
        .A(A),
        .RD(RD)
    );

    dmem #(.MEMFILE({DIR, "conv_data.hex"})) dut_init (
        .clk(clk),
        .WE(WE_init),
        .WD(WD_init),
        .A(A_init),
        .RD(RD_init)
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

        // 6. MEMFILE initialization check (conv_data.hex)
        // x[0..7] at bytes 0..28 -> values 1..8
        for (idx = 0; idx < 8; idx = idx + 1) begin
            A_init = idx * 4;
            #1;
            if (RD_init !== (idx + 1)) begin
                $display("FAIL conv_data x[%0d] at A=%0d: got %0d, expected %0d",
                         idx, A_init, RD_init, idx + 1);
                errors = errors + 1;
            end
        end

        // h[0..3] at bytes 32..44 -> values 2, 1, 3, -1 (0xFFFFFFFF)
        A_init = 32'd32; #1;
        if (RD_init !== 32'd2) begin $display("FAIL h[0]: got 0x%08h", RD_init); errors = errors + 1; end
        A_init = 32'd36; #1;
        if (RD_init !== 32'd1) begin $display("FAIL h[1]: got 0x%08h", RD_init); errors = errors + 1; end
        A_init = 32'd40; #1;
        if (RD_init !== 32'd3) begin $display("FAIL h[2]: got 0x%08h", RD_init); errors = errors + 1; end
        A_init = 32'd44; #1;
        if (RD_init !== 32'hFFFF_FFFF) begin $display("FAIL h[3]: got 0x%08h", RD_init); errors = errors + 1; end

        // y[0] at byte 64 starts at 0, then writes/reads 9
        A_init = 32'd64; #1;
        if (RD_init !== 32'd0) begin
            $display("FAIL y[0] initial at A=64: got 0x%08h, expected 0", RD_init);
            errors = errors + 1;
        end
        WE_init = 1'b1;
        WD_init = 32'd9;
        @(posedge clk); #1;
        WE_init = 1'b0;
        if (RD_init !== 32'd9) begin
            $display("FAIL y[0] write at A=64: got 0x%08h, expected 9", RD_init);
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
