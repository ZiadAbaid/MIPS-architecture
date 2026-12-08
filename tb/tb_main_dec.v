// tb_main_dec: Self-checking testbench for main decoder.
`timescale 1ns/1ps 
`default_nettype none 

module tb_main_dec; 
    reg [5:0] Op;
    wire RegWrite; 
    wire MemtoReg;
    wire MemWrite;
    wire Branch;
    wire [2:0] ALUOp;
    wire ALUSrc;
    wire RegDst;
    wire Jump;
    wire ZeroExt;
    wire MAC;

    integer errors = 0;

    main_dec dut (
        .Op(Op),
        .RegWrite(RegWrite),
        .MemtoReg(MemtoReg),
        .MemWrite(MemWrite),
        .Branch(Branch),
        .ALUOp(ALUOp),
        .ALUSrc(ALUSrc),
        .RegDst(RegDst),
        .Jump(Jump),
        .ZeroExt(ZeroExt),
        .MAC(MAC)
    );

    task check_signals;
        input [5:0]  op_in;
        input        exp_rw;
        input        exp_mr;
        input        exp_mw;
        input        exp_br;
        input [2:0]  exp_aluop;
        input        exp_as;
        input        exp_rd;
        input        exp_j;
        input        exp_ze;
        input        exp_mac;
        input [63:0] name;
        begin
            Op = op_in;
            #1;
            if (RegWrite !== exp_rw || MemtoReg !== exp_mr || MemWrite !== exp_mw ||
                Branch !== exp_br || ALUOp !== exp_aluop || ALUSrc !== exp_as ||
                RegDst !== exp_rd || Jump !== exp_j || ZeroExt !== exp_ze || MAC !== exp_mac) begin
                $display("FAIL %s: RW=%b(exp %b) MR=%b(exp %b) MW=%b(exp %b) BR=%b(exp %b) ALUOp=%b(exp %b) AS=%b(exp %b) RD=%b(exp %b) J=%b(exp %b) ZE=%b(exp %b) MAC=%b(exp %b)",
                         name, RegWrite, exp_rw, MemtoReg, exp_mr, MemWrite, exp_mw, Branch, exp_br, ALUOp, exp_aluop, ALUSrc, exp_as, RegDst, exp_rd, Jump, exp_j, ZeroExt, exp_ze, MAC, exp_mac);
                errors = errors + 1;
            end
        end
    endtask

    initial begin 
        // 9 standard opcodes + mac:
        // R-type: Op=000000, RW=1, MR=0, MW=0, BR=0, ALUOp=010, AS=0, RD=1, J=0, ZE=0, MAC=0
        check_signals(6'b000000, 1, 0, 0, 0, 3'b010, 0, 1, 0, 0, 0, "R-type");

        // lw: Op=100011, RW=1, MR=1, MW=0, BR=0, ALUOp=000, AS=1, RD=0, J=0, ZE=0, MAC=0
        check_signals(6'b100011, 1, 1, 0, 0, 3'b000, 1, 0, 0, 0, 0, "lw");

        // sw: Op=101011, RW=0, MR=0, MW=1, BR=0, ALUOp=000, AS=1, RD=0, J=0, ZE=0, MAC=0
        check_signals(6'b101011, 0, 0, 1, 0, 3'b000, 1, 0, 0, 0, 0, "sw");

        // beq: Op=000100, RW=0, MR=0, MW=0, BR=1, ALUOp=001, AS=0, RD=0, J=0, ZE=0, MAC=0
        check_signals(6'b000100, 0, 0, 0, 1, 3'b001, 0, 0, 0, 0, 0, "beq");

        // addi: Op=001000, RW=1, MR=0, MW=0, BR=0, ALUOp=000, AS=1, RD=0, J=0, ZE=0, MAC=0
        check_signals(6'b001000, 1, 0, 0, 0, 3'b000, 1, 0, 0, 0, 0, "addi");

        // andi: Op=001100, RW=1, MR=0, MW=0, BR=0, ALUOp=011, AS=1, RD=0, J=0, ZE=1, MAC=0
        check_signals(6'b001100, 1, 0, 0, 0, 3'b011, 1, 0, 0, 1, 0, "andi");

        // ori: Op=001101, RW=1, MR=0, MW=0, BR=0, ALUOp=100, AS=1, RD=0, J=0, ZE=1, MAC=0
        check_signals(6'b001101, 1, 0, 0, 0, 3'b100, 1, 0, 0, 1, 0, "ori");

        // xori: Op=001110, RW=1, MR=0, MW=0, BR=0, ALUOp=101, AS=1, RD=0, J=0, ZE=1, MAC=0
        check_signals(6'b001110, 1, 0, 0, 0, 3'b101, 1, 0, 0, 1, 0, "xori");

        // j: Op=000010, RW=0, MR=0, MW=0, BR=0, ALUOp=000, AS=0, RD=0, J=1, ZE=0, MAC=0
        check_signals(6'b000010, 0, 0, 0, 0, 3'b000, 0, 0, 1, 0, 0, "j");

        // mac: Op=011100, RW=1, MR=0, MW=0, BR=0, ALUOp=000, AS=0, RD=1, J=0, ZE=0, MAC=1
        check_signals(6'b011100, 1, 0, 0, 0, 3'b000, 0, 1, 0, 0, 1, "mac");

        // unknown opcode: Op=6'b111111 (all 0)
        check_signals(6'b111111, 0, 0, 0, 0, 3'b000, 0, 0, 0, 0, 0, "unknown");

        if (errors == 0)
            $display("PASS tb_main_dec");
        else
            $display("FAIL tb_main_dec: %0d errors", errors);

        $finish;
    end
endmodule
`default_nettype wire
