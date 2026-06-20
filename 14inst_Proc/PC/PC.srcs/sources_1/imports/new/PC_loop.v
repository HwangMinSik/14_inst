`timescale 1ns / 1ps
module PC_loop(clk, reset, PCinc, PCout);
input clk, reset, PCinc;
output [7:0] PCout;
wire [7:0] PCaddr;
PC PC(.clk(clk),.reset(reset),.PCinc(PCinc),.PCout(PCout),.PCin(PCout+1));
endmodule
