import java.util.Random;
import java.util.Scanner;

public class Main {
    static boolean[][] next(boolean[][] grid) {
        int h=grid.length,w=grid[0].length; boolean[][] out=new boolean[h][w];
        for(int y=0;y<h;y++) for(int x=0;x<w;x++) {
            int n=0; for(int dy=-1;dy<=1;dy++) for(int dx=-1;dx<=1;dx++) if(dx!=0||dy!=0) {
                int yy=y+dy,xx=x+dx; if(yy>=0&&yy<h&&xx>=0&&xx<w&&grid[yy][xx]) n++;
            }
            out[y][x]=grid[y][x] ? n==2||n==3 : n==3;
        } return out;
    }
    static void print(boolean[][] g) { for(boolean[] row:g){for(boolean c:row)System.out.print(c?"██":"  ");System.out.println();} }
    public static void main(String[] args) throws Exception {
        int h=args.length>0?Integer.parseInt(args[0]):20,w=args.length>1?Integer.parseInt(args[1]):40,steps=args.length>2?Integer.parseInt(args[2]):100;
        if(h<3||w<3||h>100||w>180||steps<0||steps>10000){System.err.println("Usage: java Main [height 3..100] [width 3..180] [steps 0..10000]");System.exit(2);}
        boolean[][] g=new boolean[h][w]; Random random=new Random(); for(int y=0;y<h;y++)for(int x=0;x<w;x++)g[y][x]=random.nextDouble()<.27;
        for(int i=0;i<=steps;i++){System.out.print("\033[H\033[2JGeneration "+i+"\n");print(g);if(i<steps){g=next(g);Thread.sleep(100);}}
    }
}
