`timescale 1ns/1ps 
`default_nettype none

module tb_if_id ;
reg clk =1'b0 ;
reg reset =1'b1 ;
reg [31:0] PCPlus4F = 32'd0;
reg [31:0] InstrF   = 32'd0;
wire[31:0] PCPlus4D; 
wire[31:0] InstrD; 

if_id dut(
    .clk(clk) , .reset(reset) , .PCPlus4F(PCPlus4F) , .InstrF(InstrF) , .InstrD(InstrD) , .PCPlus4D(PCPlus4D)
);

always #5 clk =~clk; 

initial begin 
    #6;
    reset =1'b0 ; PCPlus4F =32'h1111 ; InstrF = 32'hFFFF ;
    @(posedge clk);
     #1;
    $display("pcplusD=%h",PCPlus4D , "instrD=%h" , InstrD) ; 
    $finish ;
end
endmodule
`default_nettype wire 