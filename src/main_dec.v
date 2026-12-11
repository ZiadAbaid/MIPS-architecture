// Purpose: Main decoder generating control signals from the 6-bit opcode.
// Inputs:  Op[5:0]
// Outputs: RegWrite, MemtoReg, MemWrite, Branch, ALUOp[2:0], ALUSrc, RegDst, Jump, ZeroExt, MAC
`timescale 1ns/1ps 
`default_nettype none 

module main_dec(
    input wire [5:0] Op,
    output reg RegWrite, 
    output reg MemtoReg,
    output reg MemWrite,
    output reg Branch,
    output reg[2:0] ALUOp,
    output reg ALUSrc,
    output reg RegDst,
    output reg Jump,
    output reg ZeroExt,
    output reg MAC
);

always @(*) begin 
    RegWrite = 1'b0; MemtoReg = 1'b0; MemWrite = 1'b0;
    Branch = 1'b0; ALUOp = 3'b000; ALUSrc = 1'b0; RegDst = 1'b0; ZeroExt = 1'b0; Jump = 1'b0; MAC = 1'b0;
    case(Op) 
        6'b000000: begin 
            RegWrite = 1'b1; 
            RegDst = 1'b1; ALUOp = 3'b010; // R-type
        end
        6'b100011: begin
            RegWrite = 1'b1; ALUSrc = 1'b1; MemtoReg = 1'b1; 
            ALUOp = 3'b000; // lw
        end
        6'b101011: begin
            MemWrite = 1'b1; ALUSrc = 1'b1; 
            ALUOp = 3'b000; // sw
        end
        6'b001000: begin
            RegWrite = 1'b1; ALUSrc = 1'b1; 
            ALUOp = 3'b000; // addi
        end 
        6'b000100: begin 
            Branch = 1'b1;
            ALUOp = 3'b001; // beq
        end
        6'b001100: begin
            RegWrite = 1'b1; ALUSrc = 1'b1; ZeroExt = 1'b1; 
            ALUOp = 3'b011; // andi
        end
        6'b001101: begin
            RegWrite = 1'b1; ALUSrc = 1'b1; ZeroExt = 1'b1; 
            ALUOp = 3'b100; // ori
        end
        6'b001110: begin 
            RegWrite = 1'b1; ALUSrc = 1'b1; ZeroExt = 1'b1; 
            ALUOp = 3'b101; // xori
        end
        6'b000010: begin 
            Jump = 1'b1;
        end
        6'b011100: begin
            RegWrite = 1'b1; RegDst = 1'b1; MAC = 1'b1; // mac
        end
        default: begin
            RegWrite = 1'b0; MemtoReg = 1'b0; MemWrite = 1'b0; ZeroExt = 1'b0; 
            Branch = 1'b0; ALUOp = 3'b000; ALUSrc = 1'b0; RegDst = 1'b0; Jump = 1'b0; MAC = 1'b0;
        end
    endcase 
end
endmodule 
`default_nettype wire
