`timescale 1ns / 1ps
module tb_inst_mem();
reg clk;
reg [7:0] address;
wire [18:0] inst;
inst_mem inst_mem(.clk(clk),.address(address),.inst(inst));
always #100 clk<=~clk;
initial begin
#0; address<=0; clk<=0;
#200;
#200;
#200;address<=1;
#200;
#200;
#200;address<=2;
#200;
#200;
#200;address<=3;
#200;
#200;
#200;address<=4;
#200;
#200;
#200;address<=5;
#200;
#200;
#200;address<=6;
end
endmodule
