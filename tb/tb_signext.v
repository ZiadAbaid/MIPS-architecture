`timescale 1ns/1ps 
`default_nettype none

module tb_signext;
reg[15:0] a = 16'd0;
reg zeroext=1'b0;
wire[31:0] y;
integer errors=0;

signext dut(
    .a(a) , .zeroext(zeroext),.y(y)
) ;

initial begin
    a=16'h0005; zeroext = 1'b0;
    #1;
    if (y !== 32'h00000005) begin $display("FAIL 1 got=%h", y); errors = errors + 1; end

    a = 16'h0005; zeroext=1'b1;
    #1;
    if (y!==32'h00000005) begin $display("FAIL 2 got=%h", y); errors=errors+1; end

    a=16'hFFFB; zeroext=1'b0;
    #1;
    if (y !== 32'hFFFFFFFB) begin $display("FAIL 3 got=%h", y); errors = errors + 1; end

    a = 16'hFFFB; zeroext = 1'b1;
    #1;
    if (y!==32'h0000FFFB) begin $display("FAIL 4 got=%h", y); errors=errors+1; end

    a=16'h8000; zeroext = 1'b0;
    #1;
    if (y !== 32'hFFFF8000) begin $display("FAIL 5 got=%h", y); errors = errors + 1; end

    a = 16'h8000; zeroext=1'b1;
    #1;
    if (y!==32'h00008000) begin $display("FAIL 6 got=%h", y); errors=errors+1; end

    a=16'h7FFF; zeroext = 1'b0;
    #1;
    if (y !== 32'h00007FFF) begin $display("FAIL 7 got=%h", y); errors = errors + 1; end

    if (errors == 0) $display("PASS tb_signext");
    else $display("FAIL tb_signext: %0d errors", errors);
    $finish;
end
endmodule
`default_nettype wire
