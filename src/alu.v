// Purpose: 32-bit ALU executing arithmetic, logic, and variable shifts with zero flag.
// Inputs:  SrcA[31:0], SrcB[31:0], ALUControl[3:0], shamt[4:0]
// Outputs: ALUOut[31:0], Zero
`timescale 1ns/1ps 
`default_nettype none 

module alu(
    input wire[31:0]SrcA,
    input wire[31:0]SrcB,
    input wire[3:0] ALUControl,
    input wire[4:0] shamt ,  
    output reg[31:0] ALUOut ,
    output wire Zero

);

always @(*) begin 
    case (ALUControl)
    4'b0010: ALUOut=SrcA+SrcB;
    4'b0110: ALUOut=SrcA-SrcB; 
    4'b0000: ALUOut=SrcA&SrcB; 
    4'b0001: ALUOut=SrcA|SrcB;
    4'b0100: ALUOut=SrcA^SrcB;
    4'b0011: ALUOut=~(SrcA|SrcB);
    4'b1000: ALUOut=SrcB<<shamt;
    4'b1001: ALUOut=SrcB>>shamt;
    4'b1010: ALUOut=$signed(SrcB)>>>shamt;
    default: ALUOut=32'd0;
    endcase

end

assign Zero = (ALUOut==32'd0);
endmodule
`default_nettype wire
