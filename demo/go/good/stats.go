// Package stats provides small helpers for summarizing slices of numbers.
package stats

import "fmt"

// Average returns the arithmetic mean of values.
//
// It reports an error for an empty slice instead of silently dividing by
// zero, so callers are forced to decide what "the average of nothing" means.
func Average(values []float64) (float64, error) {
	if len(values) == 0 {
		return 0, fmt.Errorf("stats: cannot average an empty slice")
	}

	sum := 0.0
	for _, v := range values {
		sum += v
	}
	return sum / float64(len(values)), nil
}
