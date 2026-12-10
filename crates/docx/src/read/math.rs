// Modified from upstream by Bluetwinklez (renamed for Lantern); see NOTICE.
//! Office Math (OMML, ECMA-376 Part 1 §22.1) read with `lantern_math::omml`.

use lantern_wordmodel::math::{Math, MathJc, MathProps};
use lantern_wordmodel::props::Rgb;

use crate::xml::{El, Node};

/// This reader's tree as `lantern-xml`'s, which `lantern_math::omml` reads. Both use the canonical
/// prefixes (`m:`, `w:`, `mc:`).
// shortcut: copies the equation's subtree; goes when the reader reads lantern_xml::El directly.
fn to_lantern(e: &El) -> lantern_xml::El {
    let mut out = lantern_xml::El { name: e.name.clone(), attrs: e.attrs.clone(), children: Vec::with_capacity(e.kids.len()) };
    for k in &e.kids {
        out.children.push(match k {
            Node::El(c) => lantern_xml::Node::El(to_lantern(c)),
            Node::Text(t) => lantern_xml::Node::Text(t.clone()),
        });
    }
    out
}

/// An `m:oMath` element as an equation (structure plus its source XML).
pub fn read_omath(e: &El, jc: MathJc) -> Math {
    lantern_math::omml::read_omath(&to_lantern(e), jc)
}

/// The colour every run of `math` shares, taken off the runs (the run around the equation
/// carries it).
pub fn lift_color(math: &mut Math) -> Option<Rgb> {
    lantern_math::omml::lift_color(math)
}

/// The justification an `m:oMathPara` gives its equations.
pub fn para_jc(para: &El) -> MathJc {
    lantern_math::omml::para_jc(&to_lantern(para))
}

/// `m:mathPr` in the settings part.
pub fn read_math_pr(e: &El) -> MathProps {
    lantern_math::omml::read_math_pr(&to_lantern(e))
}
