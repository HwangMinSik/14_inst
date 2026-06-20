`timescale 1ns / 1ps
module ALU(
    input [7:0] data1, 
    input [7:0] data2,
    input [2:0] ALUOp,
    output reg [7:0] data,
    output reg zero
    );
always@(*)begin
    case(ALUOp)
        0:begin   //pass
            data=data2;
            if(data==0) zero=1;
            else zero=0;
        end
        1:begin   //add
            data=data1+data2;
            if(data==0) zero=1;
            else zero=0;
        end
        2:begin   //sub
            data=data1-data2;
            if(data==0) zero=1;
            else zero=0;
        end
        3:begin   //and
            data=data1&data2;
            if(data==0) zero=1;
            else zero=0;
        end
        4:begin   //or
            data=data1|data2;
            if(data==0) zero=1;
            else zero=0;
        end
        default:begin
            data=8'bxxxxxxxx;
            zero=1'bx;
        end
    endcase
end
endmodule
