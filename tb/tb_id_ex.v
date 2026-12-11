// tb_id_ex: Self-checking testbench for ID/EX pipeline register.
// Milestone 2: RsD/RsE and MACD/MACE added, BranchD/E and PCPlus4D/E removed, FlushE (synchronous clear) checked.
`timescale 1ns/1ps 
`default_nettype none

module tb_id_ex; 
    reg clk = 1'b0;
    reg reset = 1'b1;
    reg FlushE= 1'b0;
    reg RegWriteD = 1'b0;
    reg MemtoRegD = 1'b0;
    reg MemWriteD = 1'b0;
    reg [31:0] RD1D = 32'h00000000;
    reg [31:0] RD2D = 32'h00000000;
    reg [31:0] SignImmD = 32'h00000000;
    reg [4:0] RsD =5'b00000;
    reg [4:0] RtD = 5'b00000;
    reg [4:0] RdD = 5'b00000;
    reg [3:0] ALUControlD = 4'h0;
    reg ALUSrcD = 1'b0;
    reg RegDstD = 1'b0;
    reg MACD = 1'b0;

    wire RegWriteE;
    wire MemtoRegE;
    wire MemWriteE;
    wire [31:0] RD1E;
    wire [31:0] RD2E;
    wire [31:0] SignImmE;
    wire [4:0] RsE;
    wire [4:0] RtE;
    wire [4:0] RdE;
    wire [3:0] ALUControlE;
    wire ALUSrcE;
    wire RegDstE;
    wire MACE;

    integer errors = 0;
    reg sim_done = 1'b0;

    id_ex dut (
        .clk(clk),
        .reset(reset),
        .FlushE(FlushE),
        .RegWriteD(RegWriteD),
        .MemtoRegD(MemtoRegD),
        .MemWriteD(MemWriteD),
        .RD1D(RD1D),
        .RD2D(RD2D),
        .SignImmD(SignImmD),
        .RsD(RsD),
        .RtD(RtD),
        .RdD(RdD),
        .ALUControlD(ALUControlD),
        .ALUSrcD(ALUSrcD),
        .RegDstD(RegDstD),
        .MACD(MACD),
        .RegWriteE(RegWriteE),
        .MemtoRegE(MemtoRegE),
        .MemWriteE(MemWriteE),
        .RD1E(RD1E),
        .RD2E(RD2E),
        .SignImmE(SignImmE),
        .RsE(RsE),
        .RtE(RtE),
        .RdE(RdE),
        .ALUControlE(ALUControlE),
        .ALUSrcE(ALUSrcE),
        .RegDstE(RegDstE),
        .MACE(MACE)
    );

    always begin
        if (sim_done)
            wait (!sim_done);
        else
            #5 clk = ~clk;
    end

    task check_cleared;
        input [127:0] tag;
        begin
            if (RegWriteE !== 1'b0 || MemtoRegE !== 1'b0 || MemWriteE !== 1'b0 ||
                RD1E !== 32'd0 || RD2E !== 32'd0 || SignImmE !== 32'd0 ||
                RsE!== 5'd0 || RtE !== 5'd0 || RdE !== 5'd0 ||
                ALUControlE !== 4'd0 || ALUSrcE !== 1'b0 || RegDstE !== 1'b0 || MACE !== 1'b0) begin
                $display("FAIL: Outputs not cleared (%s)", tag);
                errors = errors + 1;
            end
        end
    endtask

    initial begin
        // 1. Initial reset check: all 12 outputs should be 0
        #2;
        check_cleared("initial reset");

        // 2. Release reset; pass data fields + ALUControlD = 4'b1010
        reset = 1'b0;
        RD1D = 32'h11111111;
        RD2D = 32'h22222222;
        SignImmD = 32'h33333333;
        RsD= 5'd11;
        RtD = 5'd12;
        RdD = 5'd13;
        ALUControlD = 4'b1010;

        @(posedge clk);
        #1;
        if (RD1E !== 32'h11111111 || RD2E !== 32'h22222222 || SignImmE !== 32'h33333333 ||
            RsE!==5'd11 || RtE !== 5'd12 || RdE !== 5'd13 || ALUControlE !== 4'b1010) begin
            $display("FAIL: Data fields or ALUControlD=4'b1010 did not pass through on posedge");
            errors = errors + 1;
        end

        // 3. Test each 1-bit control signal one at a time while others are 0
        // RegWrite only
        RegWriteD = 1'b1; MemtoRegD = 1'b0; MemWriteD = 1'b0; ALUSrcD = 1'b0; RegDstD = 1'b0;
        @(posedge clk); #1;
        if (RegWriteE !== 1'b1 || MemtoRegE !== 1'b0 || MemWriteE !== 1'b0 || ALUSrcE !== 1'b0 || RegDstE !== 1'b0) begin
            $display("FAIL: RegWrite isolated test failed");
            errors = errors + 1;
        end

        // MemtoReg only
        RegWriteD = 1'b0; MemtoRegD = 1'b1; MemWriteD = 1'b0; ALUSrcD = 1'b0; RegDstD = 1'b0;
        @(posedge clk); #1;
        if (RegWriteE !== 1'b0 || MemtoRegE !== 1'b1 || MemWriteE !== 1'b0 || ALUSrcE !== 1'b0 || RegDstE !== 1'b0) begin
            $display("FAIL: MemtoReg isolated test failed");
            errors = errors + 1;
        end

        // MemWrite only
        RegWriteD = 1'b0; MemtoRegD = 1'b0; MemWriteD = 1'b1; ALUSrcD = 1'b0; RegDstD = 1'b0;
        @(posedge clk); #1;
        if (RegWriteE !== 1'b0 || MemtoRegE !== 1'b0 || MemWriteE !== 1'b1 || ALUSrcE !== 1'b0 || RegDstE !== 1'b0) begin
            $display("FAIL: MemWrite isolated test failed");
            errors = errors + 1;
        end

        // ALUSrc only
        RegWriteD = 1'b0; MemtoRegD = 1'b0; MemWriteD = 1'b0; ALUSrcD = 1'b1; RegDstD = 1'b0;
        @(posedge clk); #1;
        if (RegWriteE !== 1'b0 || MemtoRegE !== 1'b0 || MemWriteE !== 1'b0 || ALUSrcE !== 1'b1 || RegDstE !== 1'b0) begin
            $display("FAIL: ALUSrc isolated test failed");
            errors = errors + 1;
        end

        // RegDst only
        RegWriteD = 1'b0; MemtoRegD = 1'b0; MemWriteD = 1'b0; ALUSrcD = 1'b0; RegDstD = 1'b1; MACD = 1'b0;
        @(posedge clk); #1;
        if (RegWriteE !== 1'b0 || MemtoRegE !== 1'b0 || MemWriteE !== 1'b0 || ALUSrcE !== 1'b0 || RegDstE !== 1'b1 || MACE !== 1'b0) begin
            $display("FAIL: RegDst isolated test failed");
            errors = errors + 1;
        end

        // MACD only
        RegWriteD = 1'b0; MemtoRegD = 1'b0; MemWriteD = 1'b0; ALUSrcD = 1'b0; RegDstD = 1'b0; MACD = 1'b1;
        @(posedge clk); #1;
        if (RegWriteE !== 1'b0 || MemtoRegE !== 1'b0 || MemWriteE !== 1'b0 || ALUSrcE !== 1'b0 || RegDstE !== 1'b0 || MACE !== 1'b1) begin
            $display("FAIL: MACD isolated test failed");
            errors = errors + 1;
        end

        // 4. M2: FlushE with every input non-zero -> all 13 outputs cleared at the edge (bubble)
        RegWriteD =1'b1; MemtoRegD= 1'b1; MemWriteD = 1'b1; ALUSrcD=1'b1; RegDstD =1'b1; MACD = 1'b1;
        RD1D= 32'hAAAAAAAA; RD2D =32'hBBBBBBBB; SignImmD = 32'hCCCCCCCC;
        RsD =5'd21; RtD= 5'd22; RdD = 5'd23; ALUControlD=4'b0110;
        FlushE = 1'b1;
        #1;
        if (MACE !== 1'b1) begin
            $display("FAIL: FlushE acted before the edge (must be synchronous)");
            errors = errors + 1;
        end
        @(posedge clk); #1;
        check_cleared("FlushE");

        // 5. M2: FlushE back to 0 -> the same inputs load
        FlushE= 1'b0;
        @(posedge clk); #1;
        if (RegWriteE !== 1'b1 || MemtoRegE !== 1'b1 || MemWriteE !== 1'b1 || ALUSrcE !== 1'b1 || RegDstE !== 1'b1 || MACE !== 1'b1 ||
            RD1E!==32'hAAAAAAAA || RD2E !== 32'hBBBBBBBB || SignImmE!== 32'hCCCCCCCC ||
            RsE !== 5'd21 || RtE!==5'd22 || RdE !== 5'd23 || ALUControlE !== 4'b0110) begin
            $display("FAIL: Load after FlushE failed");
            errors = errors + 1;
        end

        // 6. Mid-run async reset clears all 12 outputs immediately
        #2;
        reset = 1'b1;
        #1;
        check_cleared("mid-run async reset");

        if (errors == 0)
            $display("PASS tb_id_ex");
        else
            $display("FAIL tb_id_ex: %0d errors", errors);

        #10;
        sim_done = 1'b1;
        $finish;
    end
endmodule
`default_nettype wire
