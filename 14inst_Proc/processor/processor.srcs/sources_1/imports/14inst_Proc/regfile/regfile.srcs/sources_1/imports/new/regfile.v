`timescale 1ns / 1ps
module regfile(clk, regwrite, addr1, addr2 , write_addr, write_data, data1, data2);
input clk, regwrite;
input [4:0] addr1, addr2, write_addr;
input [7:0] write_data;
output reg [7:0] data1, data2;
reg [7:0] memory [0:31];
initial begin
    memory[31] <= 0;
end
always@(posedge clk)begin
    if(regwrite==1 && write_addr!=31) begin
        memory[write_addr] = write_data;
    end
end
always@(*)begin
    data1=memory[addr1];
    data2=memory[addr2];
end
endmodule
