`timescale 1ns/1ps
`default_nettype none 

module tb_mem_wb; 
reg clk = 1'b0;
reg reset = 1'b1; 

reg [31:0] ALUoutM = 32'd0;
reg [31:0] ReadDataM = 32'd0;
reg [4:0] WriteRegM = 5'd0;
reg MemtoRegM = 1'b0;
reg RegWriteM = 1'b0;

wire [31:0] ALUoutW;
wire [31:0] ReadDataW;
wire [4:0] WriteRegW;
wire MemtoRegW;
wire RegWriteW;

mem_wb dut(
    .clk(clk) , .reset(reset) , .ALUOutM(ALUoutM) , .ReadDataM(ReadDataM) , .WriteRegM(WriteRegM) , .RegWriteM(RegWriteM) , .MemtoRegM(MemtoRegM) ,
    .ALUOutW(ALUoutW) , .ReadDataW(ReadDataW) , .WriteRegW(WriteRegW) , .RegWriteW(RegWriteW) , .MemtoRegW(MemtoRegW)
); 

always #5 clk=~clk; 

initial begin 
    #6; 
    reset = 1'b0 ; ALUoutM = 32'h11111111 ; ReadDataM = 32'h22222222 ; WriteRegM = 5'b10101 ; RegWriteM = 1'b1 ; MemtoRegM = 1'b1 ;
    @(posedge clk); 
    #1; 
    $display("ALUoutW=%h",ALUoutW , "ReadDataW=%h" , ReadDataW , "WriteRegW=%h" , WriteRegW , "RegWriteW=%b" , RegWriteW) ;
    $finish;
end
endmodule
`default_nettype wire
