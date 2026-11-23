// Purpose: ALU decoder generating 4-bit ALU control from ALUOp and Funct fields.
// Inputs:  ALUOp[2:0], Funct[5:0]
// Outputs: ALUControl[3:0]
`timescale 1ns/1ps 
`default_nettype none 
module alu_dec (
    input wire[2:0] ALUOp,
    input wire[5:0] Funct,
    output reg[3:0] ALUControl
); 

always @(*) begin 
    case (ALUOp)
    // i_type
     3'b000: ALUControl = 4'b0010; 
     3'b001: ALUControl = 4'b0110; // sub
     3'b011: ALUControl = 4'b0000; // and
     3'b100: ALUControl = 4'b0001; // or
     3'b101: ALUControl = 4'b0100; // xor
     3'b010: begin
         case(Funct) // R_type
            6'b100000: ALUControl = 4'b0010;
            6'b100010: ALUControl = 4'b0110;
            6'b100100: ALUControl = 4'b0000; 
            6'b100101: ALUControl = 4'b0001;
            6'b100110: ALUControl = 4'b0100;
            6'b100111: ALUControl = 4'b0011;
            6'b000000: ALUControl = 4'b1000;
            6'b000010: ALUControl = 4'b1001; 
            6'b000011: ALUControl = 4'b1010;
            default:   ALUControl = 4'b0010;
        endcase
     end
     default: ALUControl = 4'b0010;
    endcase
end

endmodule 
`default_nettype wire
