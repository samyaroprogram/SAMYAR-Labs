#include <stdio.h>
#include <stdlib.h>
#include <math.h>

int main(int argc,char **argv){
    int width=argc>1?atoi(argv[1]):100,height=argc>2?atoi(argv[2]):40,max_iter=argc>3?atoi(argv[3]):80;
    if(width<10||width>2000||height<10||height>2000||max_iter<1||max_iter>10000){fprintf(stderr,"Usage: mandelbrot [width 10..2000] [height 10..2000] [iterations 1..10000]\n");return 2;}
    puts("P3");printf("%d %d\n255\n",width,height);
    for(int y=0;y<height;y++)for(int x=0;x<width;x++){
        double cr=(x-width*.72)/(width*.28)*1.5,ci=(y-height*.5)/(height*.5)*1.2,zr=0,zi=0;int n=0;
        while(zr*zr+zi*zi<=4&&n<max_iter){double next=zr*zr-zi*zi+cr;zi=2*zr*zi+ci;zr=next;n++;}
        int shade=n==max_iter?0:(int)(255.0*n/max_iter);int red=shade,green=(shade*3)%256,blue=255-shade;
        printf("%d %d %d%c",red,green,blue,(x+1)%8==0?'\n':' ');
    }
    return 0;
}
