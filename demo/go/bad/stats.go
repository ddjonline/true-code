package stats

// process the data
func process(d []float64) float64 {
	var t float64
	for _, x := range d {
		t += x
	}
	return t / float64(len(d))
}
