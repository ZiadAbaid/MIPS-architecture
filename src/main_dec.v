`timescale 1ns/1ps 
`default_nettype none 

module main_dec(
    input wire [5:0] op,
    output reg RegWriteD, 
    output reg MemtoRegD,
    output reg MemWriteD,
    output reg BranchD,
    output reg[2:0] ALUop,
    output reg ALUSrcD,
    output reg RegDstD,
    output reg jump,
    output reg ZeroExt 
);

always @(*) begin 
    RegWriteD = 1'b0 ;MemtoRegD = 1'b0 ;MemWriteD = 1'b0 ;
    BranchD = 1'b0 ;ALUop = 3'b000 ;ALUSrcD = 1'b0 ;RegDstD = 1'b0 ;ZeroExt=1'b0; jump=1'b0;
    case(op) 
        6'b000000: begin 
            RegWriteD=1'b1; 
            RegDstD=1'b1; ALUop =3'b010; //Rtype
        end
              6'b100011: begin
            RegWriteD=1'b1; ALUSrcD=1'b1; MemtoRegD=1'b1; 
            
            ALUop=3'b000; //lw
        end
        6'b101011: begin
            MemWriteD=1'b1; ALUSrcD=1'b1; 
            ALUop=3'b000; //sw
        end

        6'b001000: begin
            RegWriteD=1'b1; ALUSrcD=1'b1; 
            ALUop=3'b000; //addi , load, store 
        end 
        6'b000100: begin 
             BranchD=1'b1;
            ALUop=3'b001; //beq
        end
        6'b001100: begin
            RegWriteD=1'b1; ALUSrcD=1'b1;ZeroExt=1'b1; 
            ALUop=3'b011; //andi
        end
        6'b001101: begin
            RegWriteD=1'b1; ALUSrcD=1'b1;ZeroExt=1'b1; 
            ALUop=3'b100; //ori
        end
        6'b001110:begin 
            RegWriteD=1'b1; ALUSrcD=1'b1;ZeroExt=1'b1; 
            ALUop=3'b101; //xori
        end
        6'b000010 : begin 
            jump=1'b1;
        end

        default: begin
            RegWriteD = 1'b0 ;MemtoRegD = 1'b0 ;MemWriteD = 1'b0 ;ZeroExt=1'b0; 
            BranchD = 1'b0 ;ALUop = 3'b000 ;ALUSrcD = 1'b0 ;RegDstD = 1'b0 ;jump=1'b0;
        end

    endcase 
end
endmodule 
`default_nettype wire 