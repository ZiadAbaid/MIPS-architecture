`timescale 1ns/1ps
`default_nettype none

module datapath(
    input wire clk,
    input wire reset,
    input wire RegWriteD,
    input wire MemtoRegD,
    input wire MemWriteD,
    input wire BranchD,
    input wire[3:0] ALUControlD,
    input wire ALUSrcD,
    input wire RegDstD ,
    input wire JumpD,
    input wire ZeroExtD,
    output wire [5:0] OpD,
    output wire[5:0] FunctD,
    output wire[31:0] PCF,
    input wire [31:0] InstrF,
    output wire[31:0] ALUOutM,
    output wire[31:0] WriteDataM ,
    output wire MemWriteM,
    input wire[31:0] ReadDataM
);

wire[31:0] PCNextBrF, PCNextF, PCPlus4F;

wire [31:0] InstrD, PCPlus4D, RD1D, RD2D, SignImmD, PCJumpD;
wire[4:0] RtD, RdD;

wire[31:0] RD1E, RD2E, SignImmE, PCPlus4E;
wire [4:0] RtE, RdE;
wire RegWriteE, MemtoRegE, MemWriteE, BranchE, ALUSrcE, RegDstE;
wire[3:0] ALUControlE;
wire [31:0] SrcAE, SrcBE, WriteDataE, SignImmShE, PCBranchE, ALUOutE;
wire ZeroE;
wire[4:0] WriteRegE;

wire[31:0] PCBranchM;
wire[4:0] WriteRegM;
wire ZeroM, BranchM, RegWriteM, MemtoRegM, PCSrcM;

wire [31:0] ALUOutW, ReadDataW, ResultW;
wire[4:0] WriteRegW;
wire RegWriteW, MemtoRegW;

mux2 pcbrmux(
    .d0(PCPlus4F) , .d1(PCBranchM) , .s(PCSrcM) , .y(PCNextBrF)
);

mux2 pcmux (
    .d0(PCNextBrF),.d1(PCJumpD), .s(JumpD) , .y(PCNextF)
) ;

pc_reg pcreg(
    .clk(clk), .reset(reset) , .PCNextF(PCNextF),.PCF(PCF)
);

adder pcadd1(
    .a(PCF) , .b(32'd4) , .y(PCPlus4F)
);

if_id ifid(
    .clk(clk),.reset(reset), .InstrF(InstrF) , .PCPlus4F(PCPlus4F),
    .InstrD(InstrD) , .PCPlus4D(PCPlus4D)
) ;

assign OpD=InstrD[31:26];
assign FunctD = InstrD[5:0];
assign RtD=InstrD[20:16];
assign RdD = InstrD[15:11];
assign PCJumpD = {PCPlus4D[31:28], InstrD[25:0], 2'b00};

regfile rf (
    .clk(clk) , .WE3(RegWriteW) , .A1(InstrD[25:21]), .A2(InstrD[20:16]) , .A3(WriteRegW),
    .WD3(ResultW) , .RD1(RD1D) , .RD2(RD2D)
);

signext se(
    .a(InstrD[15:0]),.zeroext(ZeroExtD) , .y(SignImmD)
);

id_ex idex(
    .clk(clk) , .reset(reset), .RD1D(RD1D), .RD2D(RD2D) , .SignImmD(SignImmD), .PCPlus4D(PCPlus4D),
    .RtD(RtD) , .RdD(RdD), .RegWriteD(RegWriteD),.MemtoRegD(MemtoRegD), .MemWriteD(MemWriteD) ,
    .BranchD(BranchD), .ALUControlD(ALUControlD) , .ALUSrcD(ALUSrcD), .RegDstD(RegDstD),
    .RD1E(RD1E) , .RD2E(RD2E), .SignImmE(SignImmE),.PCPlus4E(PCPlus4E), .RtE(RtE), .RdE(RdE),
    .RegWriteE(RegWriteE) , .MemtoRegE(MemtoRegE), .MemWriteE(MemWriteE) ,
    .BranchE(BranchE),.ALUControlE(ALUControlE), .ALUSrcE(ALUSrcE) , .RegDstE(RegDstE)
);

assign SrcAE=RD1E;
assign WriteDataE = RD2E;

mux2 srcbmux(
    .d0(RD2E) , .d1(SignImmE),.s(ALUSrcE) , .y(SrcBE)
);

mux2 #(.WIDTH(5)) wrmux (
    .d0(RtE) , .d1(RdE) , .s(RegDstE), .y(WriteRegE)
) ;

sl2 immsh(
    .a(SignImmE),.y(SignImmShE)
);

adder pcadd2(
    .a(SignImmShE) , .b(PCPlus4E), .y(PCBranchE)
);

alu alu (
    .SrcA(SrcAE) , .SrcB(SrcBE) , .ALUControl(ALUControlE),
    .shamt(SignImmE[10:6]) , .ALUOut(ALUOutE),.Zero(ZeroE)
);

ex_mem exmem(
    .clk(clk),.reset(reset) , .ALUOutE(ALUOutE), .WriteDataE(WriteDataE) , .PCBranchE(PCBranchE),
    .WriteRegE(WriteRegE), .ZeroE(ZeroE) , .RegWriteE(RegWriteE), .MemtoRegE(MemtoRegE), .MemWriteE(MemWriteE),.BranchE(BranchE),
    .ALUOutM(ALUOutM) , .WriteDataM(WriteDataM), .PCBranchM(PCBranchM) , .WriteRegM(WriteRegM), .ZeroM(ZeroM),
    .RegWriteM(RegWriteM),.MemtoRegM(MemtoRegM) , .MemWriteM(MemWriteM), .BranchM(BranchM)
) ;

assign PCSrcM = BranchM&ZeroM;

mem_wb memwb(
    .clk(clk) , .reset(reset), .ALUOutM(ALUOutM),.ReadDataM(ReadDataM) , .WriteRegM(WriteRegM),
    .RegWriteM(RegWriteM) , .MemtoRegM(MemtoRegM),
    .ALUOutW(ALUOutW) , .ReadDataW(ReadDataW), .WriteRegW(WriteRegW), .RegWriteW(RegWriteW),.MemtoRegW(MemtoRegW)
);

mux2 resmux (
    .d0(ALUOutW) , .d1(ReadDataW),.s(MemtoRegW) , .y(ResultW)
);

endmodule
`default_nettype wire
