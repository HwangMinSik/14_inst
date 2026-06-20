`timescale 1ns / 1ps
module tb_regfile();
reg clk, regwrite;
reg [4:0] addr1, addr2, write_addr;
reg [7:0] write_data;
wire [7:0] data1, data2;
regfile regfile(.clk(clk),.regwrite(regwrite),.addr1(addr1),.addr2(addr2),.write_addr(write_addr),.write_data(write_data),.data1(data1),.data2(data2));
initial begin
clk<=0; regwrite<=0; addr1<=0; addr2<=0; write_addr<=0; write_data<=0;
#100; regwrite<=1; addr1<=0; addr2<=0; write_addr<=0; write_data<=10;
#200; regwrite<=0; addr1<=1; addr2<=0; write_addr<=1; write_data<=13;
#200; regwrite<=1; addr1<=31; addr2<=1; write_addr<=1; write_data<=4;
#200; regwrite<=0; addr1<=1; addr2<=31; write_addr<=0; write_data<=0;
end
always #100 clk<=~clk;
endmodule
