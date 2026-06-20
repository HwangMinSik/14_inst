`timescale 1ns / 1ps
module tb_ALU( );
reg [7:0] data1; 
reg [7:0] data2;
reg [2:0] ALUOp;
wire [7:0] data;
wire zero;
ALU ALU(
    .data1(data1),
    .data2(data2),
    .ALUOp(ALUOp),
    .data(data),
    .zero(zero)
    );
initial begin
#0;  data1<=8'b01010010; data2<=8'b00000101; ALUOp<=1;
#100;  ALUOp<=2;
end
endmodule
