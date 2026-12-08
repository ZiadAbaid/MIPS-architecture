// Purpose: 64-word data memory with asynchronous read and posedge synchronous write.
// Inputs:  clk, WE, WD[31:0], A[31:0]
// Outputs: RD[31:0]
`timescale 1ns/1ps
`default_nettype none

module dmem #(
    parameter MEMFILE = ""
)(
    input wire clk, 
    input wire WE,
    input wire[31:0] WD, 
    input wire[31:0] A,
    
    output wire[31:0] RD  
);
reg [31:0] RAM [0:63];
integer i; 

initial begin 
   for(i=0;i<64;i=i+1) 
    RAM[i]=32'd0 ; 
   if (MEMFILE != "")
    $readmemh(MEMFILE, RAM);
end

always @(posedge clk) begin 
    if (WE==1'b1) RAM[A[7:2]]<=WD ;  
end
assign RD=RAM[A[7:2]] ;

endmodule
`default_nettype wire
