`timescale 1ns / 1ps
module tb_PC( );
wire [7:0] PC_addr;
reg reset;
reg PCinc;
reg clk;
PC_loop PC(.clk(clk),.PCinc(PCinc),.reset(reset),.PCout(PC_addr));
initial begin
    clk<=0; reset<=1; PCinc<=0;
    #10; reset<=0; #10; reset<=1;
    #80; 
    #200;
    #200;PCinc<=1;
    #200;PCinc<=0;
    #200;
    #200;PCinc<=1;
    #200;PCinc<=0;
    #200;
    #200;PCinc<=1;
    #200;PCinc<=0;
end
always #100 clk<=~clk;
endmodule
