// Purpose: IF/ID pipeline register buffering fetch-stage instruction and incremented PC.
// Inputs:  clk, reset, PCPlus4F[31:0], InstrF[31:0]
// Outputs: InstrD[31:0], PCPlus4D[31:0]
`timescale 1ns/1ps 
`default_nettype none 

module if_id(
    input wire clk , 
    input wire reset , 
    input wire[31:0]PCPlus4F , 
    input wire[31:0]InstrF, 
    output reg[31:0]InstrD , 
    output reg[31:0]PCPlus4D
) ;

always @(posedge clk or posedge reset) begin
    if (reset ==1'b1) begin 
         InstrD <=32'b0 ; 
         PCPlus4D <=32'b0 ; 
    end
    
    else  begin 
    PCPlus4D <= PCPlus4F ; 
    InstrD<=InstrF;
    end
end

endmodule
`default_nettype wire
