`timescale 1ns / 1ps
module tb_control();
reg clk , reset;
reg [3:0] inst;
control control(.clk(clk),.reset(reset),.inst(inst));
initial begin
reset<=1; clk<=0; inst<=0;
#10; reset<=0; #10; reset<=1;
#80;inst<=0;
#200;
#200;
#200;inst<=5;
#200;
#200;
#200; inst<=9;
#200;
#200;
#200;
#200;
#200; inst<=12;
end
always #100 clk<=~clk;
endmodule
