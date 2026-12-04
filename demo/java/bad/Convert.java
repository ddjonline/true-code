package demo;

public class Convert {
    // mode: 1 = C to F, 2 = F to C
    public static double calc(double x, int mode) {
        if (mode == 1) {
            return x * 9 / 5 + 32;
        }
        if (mode == 2) {
            return (x - 32) * 5 / 9;
        }
        return 0;
    }
}
