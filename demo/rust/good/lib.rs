//! A deliberately tiny math helper that reports errors instead of panicking.

/// Divides `numerator` by `denominator`.
///
/// Dividing by zero is reported as an [`Err`] so callers decide how to
/// handle it, rather than the program panicking.
pub fn divide(numerator: i64, denominator: i64) -> Result<i64, DivisionError> {
    if denominator == 0 {
        return Err(DivisionError::ZeroDivisor);
    }
    Ok(numerator / denominator)
}

/// The reason [`divide`] rejected its input.
#[derive(Debug, PartialEq, Eq)]
pub enum DivisionError {
    ZeroDivisor,
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn divides_whole_numbers() {
        assert_eq!(divide(10, 2), Ok(5));
    }

    #[test]
    fn truncates_fractional_results() {
        assert_eq!(divide(5, 2), Ok(2));
    }

    #[test]
    fn rejects_division_by_zero() {
        assert_eq!(divide(1, 0), Err(DivisionError::ZeroDivisor));
    }
}
