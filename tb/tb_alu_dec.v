// tb_alu_dec: Self-checking testbench for ALU decoder.
`timescale 1ns/1ps 
`default_nettype none

module tb_alu_dec;
    reg [2:0] ALUOp = 3'b000;
    reg [5:0] Funct = 6'b000000;
    wire [3:0] ALUControl;
    integer errors = 0;

    alu_dec dut (
        .ALUOp(ALUOp),
        .Funct(Funct),
        .ALUControl(ALUControl)
    );

    task check_alu_dec;
        input [2:0]  aluop_in;
        input [5:0]  funct_in;
        input [3:0]  exp_ctrl;
        input [63:0] name;
        begin
            ALUOp = aluop_in;
            Funct = funct_in;
            #1;
            if (ALUControl !== exp_ctrl) begin
                $display("FAIL %s: got %b, expected %b", name, ALUControl, exp_ctrl);
                errors = errors + 1;
            end
        end
    endtask

    initial begin 
        // 5 fixed ALUOps
        check_alu_dec(3'b000, 6'b000000, 4'b0010, "ALUOp 000 (add)");
        check_alu_dec(3'b001, 6'b000000, 4'b0110, "ALUOp 001 (sub)");
        check_alu_dec(3'b011, 6'b000000, 4'b0000, "ALUOp 011 (and)");
        check_alu_dec(3'b100, 6'b000000, 4'b0001, "ALUOp 100 (or)");
        check_alu_dec(3'b101, 6'b000000, 4'b0100, "ALUOp 101 (xor)");

        // 9 R-type Functs (ALUOp = 3'b010)
        check_alu_dec(3'b010, 6'b100000, 4'b0010, "R-type add");
        check_alu_dec(3'b010, 6'b100010, 4'b0110, "R-type sub");
        check_alu_dec(3'b010, 6'b100100, 4'b0000, "R-type and");
        check_alu_dec(3'b010, 6'b100101, 4'b0001, "R-type or");
        check_alu_dec(3'b010, 6'b100110, 4'b0100, "R-type xor");
        check_alu_dec(3'b010, 6'b100111, 4'b0011, "R-type nor");
        check_alu_dec(3'b010, 6'b000000, 4'b1000, "R-type sll");
        check_alu_dec(3'b010, 6'b000010, 4'b1001, "R-type srl");
        check_alu_dec(3'b010, 6'b000011, 4'b1010, "R-type sra");

        // Unknown Funct for R-type (default = add 4'b0010)
        check_alu_dec(3'b010, 6'b111111, 4'b0010, "R-type unknown funct");

        // ALUOp = 110 / 111 (default = add 4'b0010)
        check_alu_dec(3'b110, 6'b000000, 4'b0010, "ALUOp 110 (default)");
        check_alu_dec(3'b111, 6'b000000, 4'b0010, "ALUOp 111 (default)");

        if (errors == 0)
            $display("PASS tb_alu_dec");
        else
            $display("FAIL tb_alu_dec: %0d errors", errors);

        $finish; 
    end
endmodule
`default_nettype wire
