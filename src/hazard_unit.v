// Purpose: Hazard unit. Combinational: compares the register numbers of ID, EX, MEM and WB
//          and decides what to forward and when to stall the front of the pipeline.
// Inputs:  RsD[4:0], RtD[4:0], RsE[4:0], RtE[4:0], WriteRegE[4:0], WriteRegM[4:0], WriteRegW[4:0],
//          RegWriteE, RegWriteM, RegWriteW, MemtoRegE, MemtoRegM, BranchD
// Outputs: ForwardAE[1:0], ForwardBE[1:0], ForwardAD, ForwardBD, StallF, StallD, FlushE
// Forwarding code (EX): 00 = register file, 01 = ResultW (WB), 10 = ALUOutM (MEM). MEM wins over WB.
// Register 0 is never forwarded and is never a reason to stall.
`timescale 1ns/1ps
`default_nettype none

module hazard_unit(
    input wire[4:0] RsD,
    input wire [4:0] RtD,
    input wire[4:0] RsE,
    input wire [4:0] RtE,
    input wire[4:0] WriteRegE,
    input wire [4:0] WriteRegM,
    input wire[4:0] WriteRegW,
    input wire RegWriteE,
    input wire RegWriteM ,
    input wire RegWriteW,
    input wire MemtoRegE,
    input wire MemtoRegM ,
    input wire BranchD,
    output reg [1:0] ForwardAE,
    output reg[1:0] ForwardBE,
    output wire ForwardAD,
    output wire ForwardBD,
    output wire StallF,
    output wire StallD ,
    output wire FlushE
);

wire lwstall, branchstall;

// ---------------- EX-stage forwarding (RAW 1 apart -> MEM, RAW 2 apart -> WB)
always @(*) begin
    if ((RsE!=5'b0) && (RsE == WriteRegM) && (RegWriteM==1'b1))
        ForwardAE= 2'b10;
    else if ((RsE != 5'b0) && (RsE== WriteRegW) && (RegWriteW ==1'b1))
        ForwardAE =2'b01;
    else
        ForwardAE = 2'b00;
end

always @(*) begin
    if ((RtE != 5'b0) && (RtE==WriteRegM) && (RegWriteM== 1'b1))
        ForwardBE =2'b10;
    else if ((RtE!=5'b0) && (RtE == WriteRegW) && (RegWriteW==1'b1))
        ForwardBE= 2'b01;
    else
        ForwardBE = 2'b00;
end

// ---------------- ID-stage forwarding for beq (only ALUOutM; WB is covered by the negedge regfile write)
assign ForwardAD= (RsD != 5'b0) && (RsD==WriteRegM) && RegWriteM;
assign ForwardBD = (RtD!=5'b0) && (RtD == WriteRegM) && RegWriteM;

// ---------------- Load-use: lw in EX, the instruction in ID reads its destination (RtE)
assign lwstall =MemtoRegE && (RtE != 5'b0) &&
                ((RtE==RsD) || (RtE == RtD));

// ---------------- Branch stall: beq in ID needs a value that is not ready yet
//   - an ALU instruction (or lw) in EX writes a register the beq compares
//   - a lw in MEM writes a register the beq compares (its data only exists at the end of MEM)
assign branchstall = BranchD && (
                     (RegWriteE && (WriteRegE!=5'b0) && ((WriteRegE == RsD) || (WriteRegE==RtD))) ||
                     (MemtoRegM && (WriteRegM != 5'b0) && ((WriteRegM==RsD) || (WriteRegM == RtD)))
                     );

assign StallF = lwstall || branchstall;
assign StallD= lwstall || branchstall;
assign FlushE =lwstall || branchstall;

endmodule
`default_nettype wire
