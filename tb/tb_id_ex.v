`timescale 1ns/1ps 
`default_nettype none

module tb_id_ex; 
reg clk = 1'b0;
reg reset = 1'b1;
reg RegWriteD = 1'b0;
reg MemtoRegD = 1'b0;
reg MemWriteD = 1'b0;
reg [31:0] RD1D = 32'h00000000;
reg [31:0] RD2D = 32'h00000000;
reg [31:0] SignImmD = 32'h00000000;
reg [31:0] PCPlus4D = 32'h00000000;
reg [4:0] RtD = 5'b00000;
reg [4:0] RdD = 5'b00000;
reg BranchD = 1'b0;
reg [3:0] ALUControlD = 4'h0;
reg ALUSrcD = 1'b0;
reg RegDstD = 1'b0;
wire RegWriteE;
wire MemtoRegE;
wire MemWriteE;
wire [31:0] RD1E;
wire [31:0] RD2E;
wire [31:0] SignImmE;
wire [31:0] PCPlus4E;
wire [4:0] RtE;
wire [4:0] RdE;
wire BranchE;
wire [3:0] ALUControlE;
wire ALUSrcE;
wire RegDstE;

id_ex dut(
    .clk(clk), .reset(reset) , .RegWriteD(RegWriteD), .MemtoRegD(MemtoRegD), .MemWriteD(MemWriteD), .RD1D(RD1D), 
    .RD2D(RD2D), .SignImmD(SignImmD), .PCPlus4D(PCPlus4D), .RtD(RtD), .RdD(RdD), .BranchD(BranchD), 
    .ALUControlD(ALUControlD), .ALUSrcD(ALUSrcD), .RegDstD(RegDstD),
    
    .RegWriteE(RegWriteE), .MemtoRegE(MemtoRegE), .MemWriteE(MemWriteE), .RD1E(RD1E), .RD2E(RD2E), .SignImmE(SignImmE),
     .PCPlus4E(PCPlus4E), .RtE(RtE), .RdE(RdE), .BranchE(BranchE), .ALUControlE(ALUControlE), .ALUSrcE(ALUSrcE), .RegDstE(RegDstE)
);

always #5 clk =~clk; 

initial begin
    #6;
    reset = 1'b0; 
    RegWriteD = 1'b1; 
    MemtoRegD = 1'b1; 
    MemWriteD = 1'b1; 
    RD1D = 32'h11111111; 
    RD2D = 32'h22222222; 
    SignImmD = 32'h33333333; 
    PCPlus4D = 32'h44444444; 
    RtD = 5'b10101; 
    RdD = 5'b01010; 
    BranchD = 1'b1; 
    ALUControlD = 4'hF; 
    ALUSrcD = 1'b1; 
    RegDstD = 1'b1;
    
    @(posedge clk);
     #1;
    $display("RegWriteE=%b",RegWriteE , "MemtoRegE=%b" , MemtoRegE, "MemWriteE=%b", MemWriteE, "RD1E=%h",
     RD1E, "RD2E=%h", RD2E, "SignImmE=%h", SignImmE, "PCPlus4E=%h", PCPlus4E,
      "RtE=%b", RtE, "RdE=%b", RdE, "BranchE=%b", BranchE, "ALUControlE=%h", ALUControlE, "ALUSrcE=%b", ALUSrcE,
       "RegDstE=%b", RegDstE) ; 

    $finish ;
end

endmodule
`default_nettype wire