// tb_mem_wb: Self-checking testbench for MEM/WB pipeline register.
`timescale 1ns/1ps
`default_nettype none 

module tb_mem_wb; 
    reg clk = 1'b0;
    reg reset = 1'b1; 
    reg [31:0] ALUOutM = 32'd0;
    reg [31:0] ReadDataM = 32'd0;
    reg [4:0]  WriteRegM = 5'd0;
    reg RegWriteM = 1'b0;
    reg MemtoRegM = 1'b0;

    wire [31:0] ALUOutW;
    wire [31:0] ReadDataW;
    wire [4:0]  WriteRegW;
    wire RegWriteW;
    wire MemtoRegW;

    integer errors = 0;
    reg sim_done = 1'b0;

    mem_wb dut (
        .clk(clk),
        .reset(reset),
        .ALUOutM(ALUOutM),
        .ReadDataM(ReadDataM),
        .WriteRegM(WriteRegM),
        .RegWriteM(RegWriteM),
        .MemtoRegM(MemtoRegM),
        .ALUOutW(ALUOutW),
        .ReadDataW(ReadDataW),
        .WriteRegW(WriteRegW),
        .RegWriteW(RegWriteW),
        .MemtoRegW(MemtoRegW)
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
            if (ReadDataW !== 32'd0 || ALUOutW !== 32'd0 || WriteRegW !== 5'd0 ||
                RegWriteW !== 1'b0 || MemtoRegW !== 1'b0) begin
                $display("FAIL: Outputs not cleared (%s)", tag);
                errors = errors + 1;
            end
        end
    endtask

    initial begin 
        // 1. Initial reset check: all 5 outputs cleared
        #2; 
        check_cleared("initial reset");

        // 2. Release reset and pass all 5 fields through on posedge
        reset = 1'b0;
        ALUOutM   = 32'h5E6F7A8B;
        ReadDataM = 32'hA1B2C3D4;
        WriteRegM = 5'd31;
        RegWriteM = 1'b1;
        MemtoRegM = 1'b1;

        @(posedge clk);
        #1;
        if (ReadDataW !== 32'hA1B2C3D4 || ALUOutW !== 32'h5E6F7A8B || WriteRegW !== 5'd31 ||
            RegWriteW !== 1'b1 || MemtoRegW !== 1'b1) begin
            $display("FAIL: All 5 fields pass-through failed on posedge");
            errors = errors + 1;
        end

        // 3. Test opposite patterns on RegWriteM / MemtoRegM
        // Pattern (1, 0)
        RegWriteM = 1'b1;
        MemtoRegM = 1'b0;
        @(posedge clk); #1;
        if (RegWriteW !== 1'b1 || MemtoRegW !== 1'b0) begin
            $display("FAIL: Pattern (1,0) failed on RegWriteW/MemtoRegW");
            errors = errors + 1;
        end

        // Pattern (0, 1)
        RegWriteM = 1'b0;
        MemtoRegM = 1'b1;
        @(posedge clk); #1;
        if (RegWriteW !== 1'b0 || MemtoRegW !== 1'b1) begin
            $display("FAIL: Pattern (0,1) failed on RegWriteW/MemtoRegW");
            errors = errors + 1;
        end

        // 4. Mid-run async reset clears all 5 outputs immediately
        #2;
        reset = 1'b1;
        #1;
        check_cleared("mid-run async reset");

        if (errors == 0)
            $display("PASS tb_mem_wb");
        else
            $display("FAIL tb_mem_wb: %0d errors", errors);

        #10;
        sim_done = 1'b1;
        $finish;
    end
endmodule
`default_nettype wire
