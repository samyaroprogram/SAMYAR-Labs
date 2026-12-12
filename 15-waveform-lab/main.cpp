#include <cmath>
#include <fstream>
#include <iostream>
#include <string>
#include <algorithm>

double sample(const std::string& kind, double phase) {
    const double pi = std::acos(-1.0);
    if (kind == "sine") return std::sin(2*pi*phase);
    if (kind == "square") return std::sin(2*pi*phase) >= 0 ? 1.0 : -1.0;
    if (kind == "sawtooth") return 2.0*(phase-std::floor(phase+0.5));
    throw std::invalid_argument("wave must be sine, square, or sawtooth");
}
int main(int argc, char** argv) {
    std::string wave = argc > 1 ? argv[1] : "sine";
    int count = argc > 2 ? std::max(2, std::stoi(argv[2])) : 1000;
    std::string file = argc > 3 ? argv[3] : "waveform.csv";
    if (wave != "sine" && wave != "square" && wave != "sawtooth") { std::cerr << "Usage: waveform [sine|square|sawtooth] [samples] [output.csv]\n"; return 2; }
    std::ofstream out(file); if (!out) { std::cerr << "Cannot open output file\n"; return 1; }
    out << "sample,time_seconds,value\n";
    constexpr double sample_rate = 1000.0, frequency = 5.0;
    for (int i=0; i<count; ++i) { double time=i/sample_rate; out << i << ',' << time << ',' << sample(wave,frequency*time) << '\n'; }
    std::cout << "Wrote " << count << " " << wave << " samples to " << file << '\n';
}
