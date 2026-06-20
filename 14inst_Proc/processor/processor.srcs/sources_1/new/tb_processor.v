`timescale 1ns / 1ps
module tb_processor();
reg clk , reset;
processor proc(.clk(clk),.reset(reset));
initial begin
reset<=1; clk<=0;
#10; reset<=0; #10; reset<=1;
end
always #100 clk=~clk;
endmodule
