`timescale 1ns/1ps 
`default_nettype none 
module regfile(
    input wire clk, 
    input wire[4:0]A1 , 
    input wire[4:0]A2 , 
    input wire[4:0]A3 , 
    input wire[31:0]WD3 , 
    input wire WE3 , 
    output wire[31:0]RD1 , 
    output wire[31:0]RD2  
);

reg[31:0] rf[31:0] ; 
integer i ; 

initial begin 
 for(i=0 ; i < 32 ; i=i+1)
    rf[i] =31'b0 ;
end

always @(negedge clk) begin

    if (WE3==1'b1 && A3!=5'b0)  rf[A3]<=WD3 ;
end

assign RD1 = (A1!=5'b0) ? rf[A1] : 32'b0 ;
assign RD2 = (A2!=5'b0) ? rf[A2] : 32'b0 ;

endmodule
`default_nettype wire 