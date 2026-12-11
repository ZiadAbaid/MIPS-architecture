// tb_ex_mem: Self-checking testbench for EX/MEM pipeline register.
// Milestone 2: PCBranch, Zero and Branch removed (the branch is decided in ID).
`timescale 1ns/1ps
`default_nettype none 

module tb_ex_mem;
    reg clk = 1'b0;
    reg reset = 1'b1;
    reg [31:0] ALUOutE = 32'd0;
    reg [31:0] WriteDataE = 32'd0;
    reg [4:0]  WriteRegE = 5'd0;
    reg RegWriteE = 1'b0;
    reg MemtoRegE = 1'b0;
    reg MemWriteE = 1'b0;

    wire [31:0] ALUOutM;
    wire [31:0] WriteDataM;
    wire [4:0]  WriteRegM;
    wire RegWriteM;
    wire MemtoRegM;
    wire MemWriteM;

    integer errors = 0;
    reg sim_done = 1'b0;

    ex_mem dut (
        .clk(clk),
        .reset(reset),
        .ALUOutE(ALUOutE),
        .WriteDataE(WriteDataE),
        .WriteRegE(WriteRegE),
        .RegWriteE(RegWriteE),
        .MemtoRegE(MemtoRegE),
        .MemWriteE(MemWriteE),
        .ALUOutM(ALUOutM),
        .WriteDataM(WriteDataM),
        .WriteRegM(WriteRegM),
        .RegWriteM(RegWriteM),
        .MemtoRegM(MemtoRegM),
        .MemWriteM(MemWriteM)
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
            if (ALUOutM !== 32'd0 || WriteDataM !== 32'd0 ||
                WriteRegM !== 5'd0 || RegWriteM !== 1'b0 ||
                MemtoRegM !== 1'b0 || MemWriteM !== 1'b0) begin
                $display("FAIL: Outputs not cleared (%s)", tag);
                errors = errors + 1;
            end
        end
    endtask

    initial begin 
        // 1. Initial reset check: all 6 outputs cleared
        #2; 
        check_cleared("initial reset");

        // 2. Release reset and pass all 6 fields through on posedge
        reset = 1'b0;
        ALUOutE    = 32'h11223344;
        WriteDataE = 32'h55667788;
        WriteRegE  = 5'd25;
        RegWriteE  = 1'b1;
        MemtoRegE  = 1'b1;
        MemWriteE  = 1'b1;

        @(posedge clk);
        #1;
        if (ALUOutM !== 32'h11223344 || WriteDataM !== 32'h55667788 ||
            WriteRegM !== 5'd25 || RegWriteM !== 1'b1 ||
            MemtoRegM !== 1'b1 || MemWriteM !== 1'b1) begin
            $display("FAIL: All 6 fields pass-through failed on posedge");
            errors = errors + 1;
        end

        // 3. Test each 1-bit input one at a time while others are 0
        // RegWrite only
        RegWriteE = 1'b1; MemtoRegE = 1'b0; MemWriteE = 1'b0;
        @(posedge clk); #1;
        if (RegWriteM !== 1'b1 || MemtoRegM !== 1'b0 || MemWriteM !== 1'b0) begin
            $display("FAIL: RegWrite isolated test failed");
            errors = errors + 1;
        end

        // MemtoReg only
        RegWriteE = 1'b0; MemtoRegE = 1'b1; MemWriteE = 1'b0;
        @(posedge clk); #1;
        if (RegWriteM !== 1'b0 || MemtoRegM !== 1'b1 || MemWriteM !== 1'b0) begin
            $display("FAIL: MemtoReg isolated test failed");
            errors = errors + 1;
        end

        // MemWrite only
        RegWriteE = 1'b0; MemtoRegE = 1'b0; MemWriteE = 1'b1;
        @(posedge clk); #1;
        if (RegWriteM !== 1'b0 || MemtoRegM !== 1'b0 || MemWriteM !== 1'b1) begin
            $display("FAIL: MemWrite isolated test failed");
            errors = errors + 1;
        end

        // 4. Mid-run async reset clears all 6 outputs immediately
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
