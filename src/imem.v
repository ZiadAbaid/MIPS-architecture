// Purpose: 64-word combinational instruction memory initialized from hex file.
// Inputs:  A[31:0]
// Outputs: RD[31:0]
`timescale 1ns/1ps 
`default_nettype none 

module imem #(
parameter MEMFILE="program1.hex"

)

(

    
    input wire[31:0] A ,
    output wire[31:0] RD  
);
integer i ; 
reg[31:0]RAM[0:63] ; 

initial begin 
    for(i=0 ; i< 64 ; i=i+1) 
    RAM[i] =32'd0 ;
$readmemh(MEMFILE, RAM);
end


assign RD = (A[31:8] ==24'd0)? RAM[A[7:2]] : 32'd0 ;

endmodule
`default_nettype wire
