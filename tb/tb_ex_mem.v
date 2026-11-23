// tb_ex_mem: Self-checking testbench for EX/MEM pipeline register.
`timescale 1ns/1ps
`default_nettype none 

module tb_ex_mem;
    reg clk = 1'b0;
    reg reset = 1'b1;
    reg [31:0] ALUOutE = 32'd0;
    reg [31:0] WriteDataE = 32'd0;
    reg [31:0] PCBranchE = 32'd0;
    reg [4:0]  WriteRegE = 5'd0;
    reg ZeroE = 1'b0;
    reg RegWriteE = 1'b0;
    reg MemtoRegE = 1'b0;
    reg MemWriteE = 1'b0;
    reg BranchE = 1'b0;

    wire [31:0] ALUOutM;
    wire [31:0] WriteDataM;
    wire [31:0] PCBranchM;
    wire [4:0]  WriteRegM;
    wire ZeroM;
    wire RegWriteM;
    wire MemtoRegM;
    wire MemWriteM;
    wire BranchM;

    integer errors = 0;
    reg sim_done = 1'b0;

    ex_mem dut (
        .clk(clk),
        .reset(reset),
        .ALUOutE(ALUOutE),
        .WriteDataE(WriteDataE),
        .PCBranchE(PCBranchE),
        .WriteRegE(WriteRegE),
        .ZeroE(ZeroE),
        .RegWriteE(RegWriteE),
        .MemtoRegE(MemtoRegE),
        .MemWriteE(MemWriteE),
        .BranchE(BranchE),
        .ALUOutM(ALUOutM),
        .WriteDataM(WriteDataM),
        .PCBranchM(PCBranchM),
        .WriteRegM(WriteRegM),
        .ZeroM(ZeroM),
        .RegWriteM(RegWriteM),
        .MemtoRegM(MemtoRegM),
        .MemWriteM(MemWriteM),
        .BranchM(BranchM)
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
            if (ALUOutM !== 32'd0 || WriteDataM !== 32'd0 || PCBranchM !== 32'd0 ||
                WriteRegM !== 5'd0 || ZeroM !== 1'b0 || RegWriteM !== 1'b0 ||
                MemtoRegM !== 1'b0 || MemWriteM !== 1'b0 || BranchM !== 1'b0) begin
                $display("FAIL: Outputs not cleared (%s)", tag);
                errors = errors + 1;
            end
        end
    endtask

    initial begin 
        // 1. Initial reset check: all 9 outputs cleared
        #2; 
        check_cleared("initial reset");

        // 2. Release reset and pass all 9 fields through on posedge
        reset = 1'b0;
        ALUOutE    = 32'h11223344;
        WriteDataE = 32'h55667788;
        PCBranchE  = 32'h99AABBCC;
        WriteRegE  = 5'd25;
        ZeroE      = 1'b1;
        RegWriteE  = 1'b1;
        MemtoRegE  = 1'b1;
        MemWriteE  = 1'b1;
        BranchE    = 1'b1;

        @(posedge clk);
        #1;
        if (ALUOutM !== 32'h11223344 || WriteDataM !== 32'h55667788 || PCBranchM !== 32'h99AABBCC ||
            WriteRegM !== 5'd25 || ZeroM !== 1'b1 || RegWriteM !== 1'b1 ||
            MemtoRegM !== 1'b1 || MemWriteM !== 1'b1 || BranchM !== 1'b1) begin
            $display("FAIL: All 9 fields pass-through failed on posedge");
            errors = errors + 1;
        end

        // 3. Test each 1-bit input one at a time while others are 0
        // Zero only
        ZeroE = 1'b1; RegWriteE = 1'b0; MemtoRegE = 1'b0; MemWriteE = 1'b0; BranchE = 1'b0;
        @(posedge clk); #1;
        if (ZeroM !== 1'b1 || RegWriteM !== 1'b0 || MemtoRegM !== 1'b0 || MemWriteM !== 1'b0 || BranchM !== 1'b0) begin
            $display("FAIL: Zero isolated test failed");
            errors = errors + 1;
        end

        // RegWrite only
        ZeroE = 1'b0; RegWriteE = 1'b1; MemtoRegE = 1'b0; MemWriteE = 1'b0; BranchE = 1'b0;
        @(posedge clk); #1;
        if (ZeroM !== 1'b0 || RegWriteM !== 1'b1 || MemtoRegM !== 1'b0 || MemWriteM !== 1'b0 || BranchM !== 1'b0) begin
            $display("FAIL: RegWrite isolated test failed");
            errors = errors + 1;
        end

        // MemtoReg only
        ZeroE = 1'b0; RegWriteE = 1'b0; MemtoRegE = 1'b1; MemWriteE = 1'b0; BranchE = 1'b0;
        @(posedge clk); #1;
        if (ZeroM !== 1'b0 || RegWriteM !== 1'b0 || MemtoRegM !== 1'b1 || MemWriteM !== 1'b0 || BranchM !== 1'b0) begin
            $display("FAIL: MemtoReg isolated test failed");
            errors = errors + 1;
        end

        // MemWrite only
        ZeroE = 1'b0; RegWriteE = 1'b0; MemtoRegE = 1'b0; MemWriteE = 1'b1; BranchE = 1'b0;
        @(posedge clk); #1;
        if (ZeroM !== 1'b0 || RegWriteM !== 1'b0 || MemtoRegM !== 1'b0 || MemWriteM !== 1'b1 || BranchM !== 1'b0) begin
            $display("FAIL: MemWrite isolated test failed");
            errors = errors + 1;
        end

        // Branch only
        ZeroE = 1'b0; RegWriteE = 1'b0; MemtoRegE = 1'b0; MemWriteE = 1'b0; BranchE = 1'b1;
        @(posedge clk); #1;
        if (ZeroM !== 1'b0 || RegWriteM !== 1'b0 || MemtoRegM !== 1'b0 || MemWriteM !== 1'b0 || BranchM !== 1'b1) begin
            $display("FAIL: Branch isolated test failed");
            errors = errors + 1;
        end

        // 4. Mid-run async reset clears all 9 outputs immediately
        #2;
        reset = 1'b1;
        #1;
        check_cleared("mid-run async reset");

        if (errors == 0)
            $display("PASS tb_ex_mem");
        else
            $display("FAIL tb_ex_mem: %0d errors", errors);

        #10;
        sim_done = 1'b1;
        $finish; 
    end
endmodule
`default_nettype wire
