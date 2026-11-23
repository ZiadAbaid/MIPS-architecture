// tb_alu: Self-checking testbench for 32-bit ALU.
`timescale 1ns/1ps 
`default_nettype none 

module tb_alu; 
    reg [31:0] SrcA = 32'd0; 
    reg [31:0] SrcB = 32'd0;
    reg [3:0]  ALUControl = 4'd0; 
    reg [4:0]  shamt = 5'd0;
    wire [31:0] ALUOut; 
    wire Zero; 
    integer errors = 0;

    alu dut (
        .SrcA(SrcA),
        .SrcB(SrcB),
        .ALUControl(ALUControl),
        .shamt(shamt),
        .ALUOut(ALUOut),
        .Zero(Zero)
    ); 

    task check_alu;
        input [31:0] a_in;
        input [31:0] b_in;
        input [3:0]  ctrl_in;
        input [4:0]  shamt_in;
        input [31:0] exp_out;
        input        exp_zero;
        input [63:0] name;
        begin
            SrcA = a_in;
            SrcB = b_in;
            ALUControl = ctrl_in;
            shamt = shamt_in;
            #1;
            if (ALUOut !== exp_out || Zero !== exp_zero) begin
                $display("FAIL %s: ALUOut=0x%08h (exp 0x%08h), Zero=%b (exp %b)",
                         name, ALUOut, exp_out, Zero, exp_zero);
                errors = errors + 1;
            end
        end
    endtask

    initial begin
        // 1. add: 10 + 25 = 35 (Zero = 0)
        check_alu(32'd10, 32'd25, 4'b0010, 5'd0, 32'd35, 1'b0, "add");

        // 2. sub: 40 - 15 = 25 (Zero = 0)
        check_alu(32'd40, 32'd15, 4'b0110, 5'd0, 32'd25, 1'b0, "sub non-zero");

        // sub with Zero = 1: 50 - 50 = 0
        check_alu(32'd50, 32'd50, 4'b0110, 5'd0, 32'd0, 1'b1, "sub zero");

        // 3. and: 0xFF00FF00 & 0x0F0F0F0F = 0x0F000F00
        check_alu(32'hFF00FF00, 32'h0F0F0F0F, 4'b0000, 5'd0, 32'h0F000F00, 1'b0, "and");

        // 4. or: 0xFF000000 | 0x000000FF = 0xFF0000FF
        check_alu(32'hFF000000, 32'h000000FF, 4'b0001, 5'd0, 32'hFF0000FF, 1'b0, "or");

        // 5. xor: 0xAAAAAAAA ^ 0xFFFFFFFF = 0x55555555
        check_alu(32'hAAAAAAAA, 32'hFFFFFFFF, 4'b0100, 5'd0, 32'h55555555, 1'b0, "xor");

        // 6. nor: ~(0x0000FFFF | 0x00000000) = 0xFFFF0000
        check_alu(32'h0000FFFF, 32'h00000000, 4'b0011, 5'd0, 32'hFFFF0000, 1'b0, "nor");

        // 7. sll: 5 << 2 = 20
        check_alu(32'd0, 32'd5, 4'b1000, 5'd2, 32'd20, 1'b0, "sll");

        // 8. srl: 0x80000000 >> 2 = 0x20000000
        check_alu(32'd0, 32'h80000000, 4'b1001, 5'd2, 32'h20000000, 1'b0, "srl");

        // 9. sra: negative number 0xFFFFFFF0 >>> 2 = 0xFFFFFFFC
        check_alu(32'd0, 32'hFFFFFFF0, 4'b1010, 5'd2, 32'hFFFFFFFC, 1'b0, "sra negative");

        // positive sra: 0x40000000 >>> 2 = 0x10000000
        check_alu(32'd0, 32'h40000000, 4'b1010, 5'd2, 32'h10000000, 1'b0, "sra positive");

        if (errors == 0)
            $display("PASS tb_alu");
        else
            $display("FAIL tb_alu: %0d errors", errors);

        $finish;
    end 
endmodule
`default_nettype wire
