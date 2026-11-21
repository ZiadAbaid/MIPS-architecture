`timescale 1ns / 1ps
`default_nettype none 

module tb_regfile ; 
reg clk=1'b1 ; 
reg WE3=1'b0 ; 
reg [4:0]A1=5'b0 ;
reg [4:0]A2=5'b0 ;
reg [4:0]A3=5'b0 ;
reg [31:0]WD3=32'b0 ;
wire [31:0]RD1 ;
wire [31:0]RD2 ;

regfile dut(
    .clk(clk) , .A1(A1) , .A2(A2) , .A3(A3) , .WD3(WD3) , .WE3(WE3) , .RD1(RD1) , .RD2(RD2)
); 

always #5 clk = ~clk ; 

initial begin 
    #6;
    WE3=1'b1 ; A3=5'd1 ; WD3=32'd6; 
    @(negedge clk) ;
    #1;
    WE3 =1'b1 ; A3=5'd2 ; WD3=32'd2;
    @(negedge clk) ;
    #1;
    A1=5'd1 ; A2=5'd2 ;
    #1;
    $display("RD1=%d",RD1 ) ;
    $display("RD2=%d" , RD2) ;
    $finish ; 
end
endmodule
`default_nettype wire