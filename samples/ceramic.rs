//! Sample Rust module showcasing Porcelain & Clay semantic highlighting.

use std::fmt;

/// Firing atmosphere inside a ceramic kiln.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Glaze {
    Porcelain,
    Terracotta,
    SmokyCeladon,
}

pub struct Vessel {
    pub title: String,
    pub firing_temp_c: u16,
    pub glaze: Glaze,
}

impl Vessel {
    pub const KILN_MAX_C: u16 = 1320;

    pub fn fire(title: impl Into<String>, glaze: Glaze) -> Result<Self, &'static str> {
        let temp = match glaze {
            Glaze::Porcelain => 1280,
            Glaze::Terracotta => 1040,
            Glaze::SmokyCeladon => 1245,
        };
        if temp > Self::KILN_MAX_C {
            return Err("temperature exceeds kiln rating");
        }
        Ok(Self { title: title.into(), firing_temp_c: temp, glaze })
    }
}

impl fmt::Display for Vessel {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{} ({:?} @ {}°C)", self.title, self.glaze, self.firing_temp_c)
    }
}
