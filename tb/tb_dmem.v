`timescale 1ns/1ps
`default_nettype none 

module tb_dmem;
reg clk = 1'b0; 
reg WE =1'b0; 
reg[31:0] WD =32'd0; 
reg[31:0] A=32'd0;

wire[31:0] RD ;

dmem dut(
.clk(clk) , .WE(WE) , .WD(WD) , .A(A) , .RD(RD)
);

always #5 clk=~clk ; 

initial begin 
    WE=1'b1; WD=32'd34 ; A=32'h00000004;
    @(posedge clk);
    #1;
    $display("data=%d",WD); 
    $display("RD=%d", RD);
    $finish;
    
end
endmodule
`default_nettype wire 