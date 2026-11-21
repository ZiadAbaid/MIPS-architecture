`timescale 1ps/1ps
`default_nettype none

module dmem(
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
end

always @(posedge clk) begin 
    if (WE==1'b1) RAM[A[7:2]]<=WD ;  
end
assign RD=RAM[A[7:2]] ;


endmodule

`default_nettype wire 