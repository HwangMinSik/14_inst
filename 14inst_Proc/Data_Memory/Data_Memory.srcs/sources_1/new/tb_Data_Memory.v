`timescale 1ns / 1ps
module tb_Data_Memory();
reg clk, MemRead, MemWrite;
reg [7:0] datain, address;
wire [7:0] dataout;
Data_Memory Data_Memory(.clk(clk),.MemRead(MemRead),.MemWrite(MemWrite),.datain(datain),.address(address),.dataout(dataout));
initial begin
clk<=0; MemRead<=0; MemWrite<=0; datain<=0; address<=0;
#100; MemWrite<=1; datain<=10;
#200;MemWrite<=0; MemRead<=1;
#200; address<=1;
#200;MemWrite<=1; datain<=1; MemRead<=0;
#200;MemWrite<=0; MemRead<=1;
end
always #100 clk<=~clk;
endmodule
