`timescale 1ns/1ps
`default_nettype none 

module tb_ex_mem;
reg clk = 1'b0;
reg reset = 1'b1;
reg [31:0] ALUOutE = 32'd0 ;
reg [31:0] WriteDataE = 32'd0 ;
reg [31:0] PCBranchE = 32'd0 ;
reg [4:0] WriteRegE = 5'd0 ;
reg ZeroE = 1'b0 ;
reg RegWriteE = 1'b0 ;
reg MemtoRegE = 1'b0 ;
reg MemWriteE = 1'b0 ;
reg BranchE = 1'b0 ;
wire [31:0] ALUOutM ;
wire [31:0] WriteDataM ;
wire [31:0] PCBranchM ;
wire [4:0] WriteRegM ;
wire ZeroM ;
wire RegWriteM ;
wire MemtoRegM ;
wire MemWriteM ;
wire BranchM ;

ex_mem dut(
    .clk(clk), .reset(reset) , .ALUOutE(ALUOutE), .WriteDataE(WriteDataE), .PCBranchE(PCBranchE), .WriteRegE(WriteRegE),
    .ZeroE(ZeroE), .RegWriteE(RegWriteE), .MemtoRegE(MemtoRegE), .MemWriteE(MemWriteE), .BranchE(BranchE),
    .ALUOutM(ALUOutM), .WriteDataM(WriteDataM), .PCBranchM(PCBranchM), .WriteRegM(WriteRegM), .ZeroM(ZeroM), .RegWriteM(RegWriteM),
    .MemtoRegM(MemtoRegM), .MemWriteM(MemWriteM), .BranchM(BranchM)
); 

always #5 clk=~clk; 

initial begin 
    #6; 
    reset = 1'b0 ; ALUOutE = 32'h11111111 ; WriteDataE = 32'h22222222 ; PCBranchE = 31'h33333333 ; WriteRegE = 5'b10101 ;
    ZeroE = 1'b1 ; RegWriteE = 1'b1 ; MemtoRegE = 1'b1 ; MemWriteE = 1'b1 ; BranchE = 1'b1 ;
    @(posedge clk); 
    #1;
    $display("ALUOutM=%h",ALUOutM , "WriteDataM=%h" , WriteDataM , "PCBranchM=%h" , PCBranchM , "WriteRegM=%h" , WriteRegM , "ZeroM=%b" , ZeroM , "RegWriteM=%b" , RegWriteM , "MemtoRegM=%b" , MemtoRegM , "MemWriteM=%b" , MemWriteM , "BranchM=%b" , BranchM) ;
    $finish; 
end
endmodule
`default_nettype wire