package main

import (
	"flag"
	"fmt"
	"math"
	"os"
)

func main() {
	months := flag.Int("months", 36, "number of monthly samples (1..600)")
	out := flag.String("out", "climate.svg", "SVG output path")
	flag.Parse()
	if *months < 1 || *months > 600 { fmt.Fprintln(os.Stderr, "months must be between 1 and 600"); os.Exit(2) }
	values := make([]float64, *months)
	for i := range values { values[i] = 14 + 8*math.Sin(2*math.Pi*float64(i%12)/12) + .018*float64(i) + .7*math.Sin(float64(i)*1.71) }
	f, err := os.Create(*out); if err != nil { fmt.Fprintln(os.Stderr, err); os.Exit(1) }; defer f.Close()
	const width, height, pad = 900, 440, 55
	fmt.Fprintf(f, `<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">`+"\n", width,height,width,height)
	fmt.Fprintln(f, `<rect width="100%" height="100%" fill="#101827"/><text x="55" y="28" fill="white" font-family="sans-serif" font-size="18">Synthetic monthly temperature series</text><text x="55" y="48" fill="#fbbf24" font-family="sans-serif" font-size="11">ILLUSTRATIVE SYNTHETIC DATA • NOT OBSERVATIONS OR A FORECAST</text>`)
	min,max:=0.0,30.0
	for j:=0;j<=4;j++ { y:=float64(pad)+(height-2*pad)*float64(j)/4; v:=max-(max-min)*float64(j)/4; fmt.Fprintf(f, `<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#34445c"/><text x="8" y="%.1f" fill="#b9c8dc" font-size="12">%.0f C</text>`+"\n",pad,y,width-pad,y,y+4,v) }
	fmt.Fprint(f, `<polyline fill="none" stroke="#55c6e8" stroke-width="2.5" points="`)
	for i,v:=range values { x:=float64(pad)+(width-2*pad)*float64(i)/math.Max(1,float64(len(values)-1)); y:=float64(height-pad)-(v-min)/(max-min)*(height-2*pad); fmt.Fprintf(f,"%.1f,%.1f ",x,y) }
	fmt.Fprintln(f, `"/>`)
	fmt.Fprintln(f, `<text x="450" y="425" text-anchor="middle" fill="#b9c8dc" font-family="sans-serif" font-size="12">Month index</text></svg>`)
	fmt.Printf("Generated %d synthetic monthly values in %s\n", *months, *out)
}
