// Purpose: 5-stage pipelined MIPS32 datapath with hazard handling (Milestone 2, Part A).
//          The branch is decided in ID (EqualD, PCSrcD), forwarding muxes feed EX and the ID comparator,
//          and hazard_unit stalls IF/ID and flushes EX for load-use and branch hazards.
// Inputs:  clk, reset, RegWriteD, MemtoRegD, MemWriteD, BranchD, ALUControlD[3:0], ALUSrcD, RegDstD,
//          JumpD, ZeroExtD, MACD, InstrF[31:0], ReadDataM[31:0]
// Outputs: OpD[5:0], FunctD[5:0], PCF[31:0], ALUOutM[31:0], WriteDataM[31:0], MemWriteM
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
    input wire MACD,
    output wire [5:0] OpD,
    output wire[5:0] FunctD,
    output wire[31:0] PCF,
    input wire [31:0] InstrF,
    output wire[31:0] ALUOutM,
    output wire[31:0] WriteDataM ,
    output wire MemWriteM,
    input wire[31:0] ReadDataM
);

// ---------------- IF
wire[31:0] PCNextBrF, PCNextF, PCPlus4F;
wire StallF;

// ---------------- ID
wire [31:0] InstrD, PCPlus4D, RD1D, RD2D, SignImmD, PCJumpD;
wire [31:0] SignImmShD, PCBranchD, SrcAD, SrcBD;
wire[4:0] RsD, RtD, RdD;
wire EqualD, PCSrcD, StallD, FlushD, ForwardAD, ForwardBD;

// ---------------- EX
wire[31:0] RD1E, RD2E, SignImmE;
wire [4:0] RsE, RtE, RdE;
wire RegWriteE, MemtoRegE, MemWriteE, ALUSrcE, RegDstE, MACE;
wire[3:0] ALUControlE;
wire [31:0] SrcAE, SrcBE, WriteDataE, ALUResultE, MACResultE, ALUOutE;
wire[4:0] WriteRegE;
wire [1:0] ForwardAE, ForwardBE;
wire FlushE;

// ---------------- MEM
wire[4:0] WriteRegM;
wire RegWriteM, MemtoRegM;

// ---------------- WB
wire [31:0] ALUOutW, ReadDataW, ResultW;
wire[4:0] WriteRegW;
wire RegWriteW, MemtoRegW;

// ================================================================ IF
// M2: the branch target and PCSrc now come from ID, not from MEM
mux2 pcbrmux(
    .d0(PCPlus4F) , .d1(PCBranchD) , .s(PCSrcD) , .y(PCNextBrF)
);

mux2 pcmux (
    .d0(PCNextBrF),.d1(PCJumpD), .s(JumpD) , .y(PCNextF)
) ;

pc_reg pcreg(
    .clk(clk), .reset(reset) , .StallF(StallF), .PCNextF(PCNextF),.PCF(PCF)
);

adder pcadd1(
    .a(PCF) , .b(32'd4) , .y(PCPlus4F)
);

if_id ifid(
    .clk(clk),.reset(reset), .StallD(StallD), .FlushD(FlushD),
    .InstrF(InstrF) , .PCPlus4F(PCPlus4F),
    .InstrD(InstrD) , .PCPlus4D(PCPlus4D)
) ;

// ================================================================ ID
assign OpD=InstrD[31:26];
assign FunctD = InstrD[5:0];
assign RsD =InstrD[25:21];
assign RtD=InstrD[20:16];
assign RdD = InstrD[15:11];
assign PCJumpD = {PCPlus4D[31:28], InstrD[25:0], 2'b00};

regfile rf (
    .clk(clk) , .WE3(RegWriteW) , .A1(RsD), .A2(RtD) , .A3(WriteRegW),
    .WD3(ResultW) , .RD1(RD1D) , .RD2(RD2D)
);

signext se(
    .a(InstrD[15:0]),.zeroext(ZeroExtD) , .y(SignImmD)
);

// M2: branch target adder moved from EX to ID
sl2 immsh(
    .a(SignImmD),.y(SignImmShD)
);

adder pcadd2(
    .a(SignImmShD) , .b(PCPlus4D), .y(PCBranchD)
);

// M2: beq compares in ID, so a value still in MEM is forwarded to the comparator
mux2 forwardadmux(
    .d0(RD1D) , .d1(ALUOutM), .s(ForwardAD) , .y(SrcAD)
);

mux2 forwardbdmux (
    .d0(RD2D), .d1(ALUOutM) , .s(ForwardBD), .y(SrcBD)
);

assign EqualD= (SrcAD == SrcBD);
assign PCSrcD =BranchD & EqualD;
assign FlushD = PCSrcD | JumpD;     // M2: kill the instruction fetched after a taken beq or a j

id_ex idex(
    .clk(clk) , .reset(reset), .FlushE(FlushE),
    .RD1D(RD1D), .RD2D(RD2D) , .SignImmD(SignImmD),
    .RsD(RsD), .RtD(RtD) , .RdD(RdD), .RegWriteD(RegWriteD),.MemtoRegD(MemtoRegD), .MemWriteD(MemWriteD) ,
    .ALUControlD(ALUControlD) , .ALUSrcD(ALUSrcD), .RegDstD(RegDstD), .MACD(MACD),
    .RD1E(RD1E) , .RD2E(RD2E), .SignImmE(SignImmE), .RsE(RsE), .RtE(RtE), .RdE(RdE),
    .RegWriteE(RegWriteE) , .MemtoRegE(MemtoRegE), .MemWriteE(MemWriteE) ,
    .ALUControlE(ALUControlE), .ALUSrcE(ALUSrcE) , .RegDstE(RegDstE), .MACE(MACE)
);

// ================================================================ EX
// M2: 00 = register file, 01 = ResultW, 10 = ALUOutM
mux3 forwardaemux(
    .d0(RD1E) , .d1(ResultW), .d2(ALUOutM) , .s(ForwardAE), .y(SrcAE)
);

mux3 forwardbemux (
    .d0(RD2E), .d1(ResultW) , .d2(ALUOutM), .s(ForwardBE) , .y(WriteDataE)
);

// M2: d0 is the forwarded WriteDataE, so sw stores the forwarded value too
mux2 srcbmux(
    .d0(WriteDataE) , .d1(SignImmE),.s(ALUSrcE) , .y(SrcBE)
);

mux2 #(.WIDTH(5)) wrmux (
    .d0(RtE) , .d1(RdE) , .s(RegDstE), .y(WriteRegE)
) ;

// M2: Zero is no longer used, the branch is decided in ID
alu alu (
    .SrcA(SrcAE) , .SrcB(SrcBE) , .ALUControl(ALUControlE),
    .shamt(SignImmE[10:6]) , .ALUOut(ALUResultE),.Zero()
);

// M2 Part B: MAC unit runs in parallel with ALU; exmux picks MACResultE when MACE = 1
mac_unit mac (
    .clk(clk), .reset(reset), .MACE(MACE), .AccE(SignImmE[6]),
    .SrcAE(SrcAE), .SrcBE(SrcBE), .MACResult(MACResultE)
);

mux2 exmux (
    .d0(ALUResultE), .d1(MACResultE), .s(MACE), .y(ALUOutE)
);

ex_mem exmem(
    .clk(clk),.reset(reset) , .ALUOutE(ALUOutE), .WriteDataE(WriteDataE) ,
    .WriteRegE(WriteRegE), .RegWriteE(RegWriteE), .MemtoRegE(MemtoRegE), .MemWriteE(MemWriteE),
    .ALUOutM(ALUOutM) , .WriteDataM(WriteDataM), .WriteRegM(WriteRegM),
    .RegWriteM(RegWriteM),.MemtoRegM(MemtoRegM) , .MemWriteM(MemWriteM)
) ;

// ================================================================ MEM / WB
mem_wb memwb(
    .clk(clk) , .reset(reset), .ALUOutM(ALUOutM),.ReadDataM(ReadDataM) , .WriteRegM(WriteRegM),
    .RegWriteM(RegWriteM) , .MemtoRegM(MemtoRegM),
    .ALUOutW(ALUOutW) , .ReadDataW(ReadDataW), .WriteRegW(WriteRegW), .RegWriteW(RegWriteW),.MemtoRegW(MemtoRegW)
);

mux2 resmux (
    .d0(ALUOutW) , .d1(ReadDataW),.s(MemtoRegW) , .y(ResultW)
);

// ================================================================ hazard unit
hazard_unit hu(
    .RsD(RsD), .RtD(RtD) , .RsE(RsE), .RtE(RtE),
    .WriteRegE(WriteRegE) , .WriteRegM(WriteRegM), .WriteRegW(WriteRegW),
    .RegWriteE(RegWriteE), .RegWriteM(RegWriteM) , .RegWriteW(RegWriteW),
    .MemtoRegE(MemtoRegE) , .MemtoRegM(MemtoRegM), .BranchD(BranchD),
    .ForwardAE(ForwardAE), .ForwardBE(ForwardBE) , .ForwardAD(ForwardAD), .ForwardBD(ForwardBD),
    .StallF(StallF) , .StallD(StallD), .FlushE(FlushE)
);

endmodule
`default_nettype wire
