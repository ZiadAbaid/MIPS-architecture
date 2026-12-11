// tb_if_id: Self-checking testbench for IF/ID pipeline register.
// Milestone 2: also checks StallD (hold), FlushD (synchronous clear) and that hold beats clear.
`timescale 1ns/1ps 
`default_nettype none

module tb_if_id;
    reg clk = 1'b0;
    reg reset = 1'b1;
    reg StallD= 1'b0;
    reg FlushD =1'b0;
    reg [31:0] PCPlus4F = 32'd0;
    reg [31:0] InstrF   = 32'd0;
    wire [31:0] PCPlus4D; 
    wire [31:0] InstrD; 
    integer errors = 0;
    reg sim_done = 1'b0;

    if_id dut (
        .clk(clk),
        .reset(reset),
        .StallD(StallD),
        .FlushD(FlushD),
        .PCPlus4F(PCPlus4F),
        .InstrF(InstrF),
        .InstrD(InstrD),
        .PCPlus4D(PCPlus4D)
    );

    always begin
        if (sim_done)
            wait (!sim_done);
        else
            #5 clk = ~clk;
    end

    initial begin
        // 1. Initial reset check at t=2ns (reset is active high)
        #2;
        if (InstrD !== 32'd0) begin
            $display("FAIL: Reset did not clear InstrD (got 0x%08h)", InstrD);
            errors = errors + 1;
        end
        if (PCPlus4D !== 32'd0) begin
            $display("FAIL: Reset did not clear PCPlus4D (got 0x%08h)", PCPlus4D);
            errors = errors + 1;
        end

        // 2. Release reset and present new inputs before posedge
        reset = 1'b0;
        PCPlus4F = 32'h00000004;
        InstrF   = 32'h20080005;

        // Verify outputs do not change before posedge (clk is still 0 at t=4)
        #2;
        if (InstrD !== 32'd0 || PCPlus4D !== 32'd0) begin
            $display("FAIL: Outputs changed before posedge (InstrD=0x%08h, PCPlus4D=0x%08h)", InstrD, PCPlus4D);
            errors = errors + 1;
        end

        // 3. Capture on posedge clk
        @(posedge clk);
        #1;
        if (InstrD !== 32'h20080005) begin
            $display("FAIL: InstrD !== 0x20080005 (got 0x%08h)", InstrD);
            errors = errors + 1;
        end
        if (PCPlus4D !== 32'h00000004) begin
            $display("FAIL: PCPlus4D !== 0x00000004 (got 0x%08h)", PCPlus4D);
            errors = errors + 1;
        end

        // Present next values
        PCPlus4F = 32'h00000008;
        InstrF   = 32'h2009000A;

        // Verify outputs do not change before next posedge
        #2;
        if (InstrD !== 32'h20080005 || PCPlus4D !== 32'h00000004) begin
            $display("FAIL: Outputs did not hold prior value before posedge");
            errors = errors + 1;
        end

        // Capture second value on posedge
        @(posedge clk);
        #1;
        if (InstrD !== 32'h2009000A || PCPlus4D !== 32'h00000008) begin
            $display("FAIL: Capture 2 failed (InstrD=0x%08h, PCPlus4D=0x%08h)", InstrD, PCPlus4D);
            errors = errors + 1;
        end

        // 4. M2: StallD = 1 holds both outputs at the edge
        StallD =1'b1;
        PCPlus4F= 32'h0000000C;
        InstrF = 32'h01095020;
        @(posedge clk);
        #1;
        if (InstrD!==32'h2009000A || PCPlus4D !== 32'h00000008) begin
            $display("FAIL: StallD did not hold (InstrD=0x%08h, PCPlus4D=0x%08h)", InstrD, PCPlus4D);
            errors = errors + 1;
        end

        // 5. M2: StallD and FlushD both 1 -> hold beats clear
        FlushD= 1'b1;
        @(posedge clk);
        #1;
        if (InstrD !== 32'h2009000A || PCPlus4D!==32'h00000008) begin
            $display("FAIL: Hold must beat clear (InstrD=0x%08h, PCPlus4D=0x%08h)", InstrD, PCPlus4D);
            errors = errors + 1;
        end

        // 6. M2: FlushD alone clears at the edge, not before (synchronous)
        StallD = 1'b0;
        #1;
        if (InstrD!== 32'h2009000A) begin
            $display("FAIL: FlushD cleared before the edge (InstrD=0x%08h)", InstrD);
            errors = errors + 1;
        end
        @(posedge clk);
        #1;
        if (InstrD !== 32'd0 || PCPlus4D !== 32'd0) begin
            $display("FAIL: FlushD did not clear (InstrD=0x%08h, PCPlus4D=0x%08h)", InstrD, PCPlus4D);
            errors = errors + 1;
        end

        // 7. M2: both back to 0 -> loads again
        FlushD =1'b0;
        @(posedge clk);
        #1;
        if (InstrD!==32'h01095020 || PCPlus4D !== 32'h0000000C) begin
            $display("FAIL: Load after flush failed (InstrD=0x%08h, PCPlus4D=0x%08h)", InstrD, PCPlus4D);
            errors = errors + 1;
        end

        // 8. Mid-run async reset clears both immediately (without clock edge), even with StallD = 1
        #2;
        StallD= 1'b1;
        reset = 1'b1;
        #1;
        if (InstrD !== 32'd0) begin
            $display("FAIL: Mid-run async reset did not clear InstrD immediately (got 0x%08h)", InstrD);
            errors = errors + 1;
        end
        if (PCPlus4D !== 32'd0) begin
            $display("FAIL: Mid-run async reset did not clear PCPlus4D immediately (got 0x%08h)", PCPlus4D);
            errors = errors + 1;
        end

        if (errors == 0)
            $display("PASS tb_if_id");
        else
            $display("FAIL tb_if_id: %0d errors", errors);

        // Hold cleanly for waveform visualization then shut off clock
        #10;
        sim_done = 1'b1;
        $finish;
    end
endmodule
`default_nettype wire
