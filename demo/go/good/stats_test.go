package stats

import (
	"math"
	"testing"
)

func TestAverage(t *testing.T) {
	tests := []struct {
		name   string
		values []float64
		want   float64
	}{
		{name: "single value", values: []float64{5}, want: 5},
		{name: "whole numbers", values: []float64{1, 2, 3, 4}, want: 2.5},
		{name: "negative and positive", values: []float64{-2, -1, 0, 1, 2}, want: 0},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			got, err := Average(tt.values)
			if err != nil {
				t.Fatalf("Average(%v) returned error: %v", tt.values, err)
			}
			if math.Abs(got-tt.want) > 1e-9 {
				t.Errorf("Average(%v) = %v, want %v", tt.values, got, tt.want)
			}
		})
	}
}

func TestAverageEmptySlice(t *testing.T) {
	if _, err := Average(nil); err == nil {
		t.Error("Average(nil) returned no error; want an error")
	}
}
