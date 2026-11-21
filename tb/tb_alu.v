`timescale 1ns/1ps 
`default_nettype none 

module tb_alu ; 
reg[31:0] SrcA=32'd0; 
reg[31:0] SrcB=32'd0;
reg[3:0] ALUControl=4'd0; 
reg[4:0] shamt =5'd0;
wire[31:0] ALUOut ; 
wire Zero ; 

alu dut(
    .SrcA(SrcA) , .SrcB(SrcB) , .ALUControl(ALUControl) , .shamt(shamt) , .ALUOut(ALUOut) , .Zero(Zero)
); 

initial begin 
    SrcA=32'd40; SrcB=32'd30; ALUControl=4'b0110; shamt=5'd3 ; 
    #2
    $display("result=%d" , ALUOut ); 
    $display("Zero=%d" , Zero) ;
    $finish ;
end 
endmodule
`default_nettype wire  

