`timescale 1ns / 1ps
module ALU(
    input [7:0] d1, 
    input [7:0] d2,
    input [2:0] ALUOp,
    output reg [7:0] out,
    output reg zero
    );
always@(*)begin
    case(ALUOp)
        0:begin   //pass
            out=d2;
            if(out==0) zero=1;
            else zero=0;
        end
        1:begin   //add
            out=d1+d2;
            if(out==0) zero=1;
            else zero=0;
        end
        2:begin   //sub
            out=d1-d2;
            if(out==0) zero=1;
            else zero=0;
        end
        3:begin   //and
            out=d1&d2;
            if(out==0) zero=1;
            else zero=0;
        end
        4:begin   //or
            out=d1|d2;
            if(out==0) zero=1;
            else zero=0;
        end
        default:begin
            out=8'bxxxxxxxx;
            zero=1'bx;
        end
    endcase
end
endmodule
