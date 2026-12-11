// tb_control_unit: Self-checking testbench for control unit (main_dec + alu_dec).
`timescale 1ns/1ps 
`default_nettype none 

module tb_control_unit; 
    reg [5:0] Op = 6'b000000;
    reg [5:0] Funct = 6'b000000;
    wire RegWriteD;
    wire MemtoRegD;
    wire MemWriteD;
    wire BranchD;
    wire [3:0] ALUControlD;
    wire ALUSrcD;
    wire RegDstD;
    wire JumpD;
    wire ZeroExtD;
    wire MACD;
    integer errors = 0;

    control_unit dut (
        .Op(Op),
        .Funct(Funct),
        .RegWriteD(RegWriteD),
        .MemtoRegD(MemtoRegD),
        .MemWriteD(MemWriteD),
        .BranchD(BranchD),
        .ALUControlD(ALUControlD),
        .ALUSrcD(ALUSrcD),
        .RegDstD(RegDstD),
        .JumpD(JumpD),
        .ZeroExtD(ZeroExtD),
        .MACD(MACD)
    );

    task check_cu;
        input [5:0]  op_in;
        input [5:0]  funct_in;
        input        exp_rw;
        input        exp_mr;
        input        exp_mw;
        input        exp_br;
        input [3:0]  exp_aluc;
        input        exp_as;
        input        exp_rd;
        input        exp_j;
        input        exp_ze;
        input        exp_mac;
        input [63:0] name;
        begin
            Op = op_in;
            Funct = funct_in;
            #1;
            if (RegWriteD !== exp_rw || MemtoRegD !== exp_mr || MemWriteD !== exp_mw ||
                BranchD !== exp_br || ALUControlD !== exp_aluc || ALUSrcD !== exp_as ||
                RegDstD !== exp_rd || JumpD !== exp_j || ZeroExtD !== exp_ze || MACD !== exp_mac) begin
                $display("FAIL %s: RW=%b(exp %b) MR=%b(exp %b) MW=%b(exp %b) BR=%b(exp %b) ALUC=%b(exp %b) AS=%b(exp %b) RD=%b(exp %b) J=%b(exp %b) ZE=%b(exp %b) MAC=%b(exp %b)",
                         name, RegWriteD, exp_rw, MemtoRegD, exp_mr, MemWriteD, exp_mw, BranchD, exp_br, ALUControlD, exp_aluc, ALUSrcD, exp_as, RegDstD, exp_rd, JumpD, exp_j, ZeroExtD, exp_ze, MACD, exp_mac);
                errors = errors + 1;
            end
        end
    endtask

    initial begin 
        // 9 R-type instructions (Op=6'b000000)
        check_cu(6'b000000, 6'b100000, 1, 0, 0, 0, 4'b0010, 0, 1, 0, 0, 0, "add");
        check_cu(6'b000000, 6'b100010, 1, 0, 0, 0, 4'b0110, 0, 1, 0, 0, 0, "sub");
        check_cu(6'b000000, 6'b100100, 1, 0, 0, 0, 4'b0000, 0, 1, 0, 0, 0, "and");
        check_cu(6'b000000, 6'b100101, 1, 0, 0, 0, 4'b0001, 0, 1, 0, 0, 0, "or");
        check_cu(6'b000000, 6'b100110, 1, 0, 0, 0, 4'b0100, 0, 1, 0, 0, 0, "xor");
        check_cu(6'b000000, 6'b100111, 1, 0, 0, 0, 4'b0011, 0, 1, 0, 0, 0, "nor");
        check_cu(6'b000000, 6'b000000, 1, 0, 0, 0, 4'b1000, 0, 1, 0, 0, 0, "sll");
        check_cu(6'b000000, 6'b000010, 1, 0, 0, 0, 4'b1001, 0, 1, 0, 0, 0, "srl");
        check_cu(6'b000000, 6'b000011, 1, 0, 0, 0, 4'b1010, 0, 1, 0, 0, 0, "sra");

        // 7 I-type instructions
        check_cu(6'b001000, 6'b000000, 1, 0, 0, 0, 4'b0010, 1, 0, 0, 0, 0, "addi");
        check_cu(6'b001100, 6'b000000, 1, 0, 0, 0, 4'b0000, 1, 0, 0, 1, 0, "andi");
        check_cu(6'b001101, 6'b000000, 1, 0, 0, 0, 4'b0001, 1, 0, 0, 1, 0, "ori");
        check_cu(6'b001110, 6'b000000, 1, 0, 0, 0, 4'b0100, 1, 0, 0, 1, 0, "xori");
        check_cu(6'b100011, 6'b000000, 1, 1, 0, 0, 4'b0010, 1, 0, 0, 0, 0, "lw");
        check_cu(6'b101011, 6'b000000, 0, 0, 1, 0, 4'b0010, 1, 0, 0, 0, 0, "sw");
        check_cu(6'b000100, 6'b000000, 0, 0, 0, 1, 4'b0110, 0, 0, 0, 0, 0, "beq");

        // 1 J-type instruction
        check_cu(6'b000010, 6'b000000, 0, 0, 0, 0, 4'b0010, 0, 0, 1, 0, 0, "j");

        // Custom R-type MAC instruction (Op=6'b011100, Funct=6'b110000)
        check_cu(6'b011100, 6'b110000, 1, 0, 0, 0, 4'b0010, 0, 1, 0, 0, 1, "mac");

        // nop: Op=0, Funct=0 (encodes as sll $zero, $zero, 0)
        check_cu(6'b000000, 6'b000000, 1, 0, 0, 0, 4'b1000, 0, 1, 0, 0, 0, "nop");

        // unknown opcode (6'b111111) -> all control 0, ALUControl default add (4'b0010)
        check_cu(6'b111111, 6'b000000, 0, 0, 0, 0, 4'b0010, 0, 0, 0, 0, 0, "unknown");

        if (errors == 0)
            $display("PASS tb_control_unit");
        else
            $display("FAIL tb_control_unit: %0d errors", errors);

        $finish; 
    end
endmodule
`default_nettype wire
